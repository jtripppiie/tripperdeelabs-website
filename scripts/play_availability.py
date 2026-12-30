"""Verified public-listing overrides for explicitly selected product routes.

Legacy generators contain older feature and launch copy. This release registry is
applied by page_template after rendering, so those generators cannot restore the
old availability on the selected pages. Privacy, support and unlisted products
are returned byte-for-byte unchanged. --write refreshes only the 23 products and
their existing homepage entries; it never deploys or regenerates other pages.
"""
from functools import lru_cache
from pathlib import Path
import argparse
import json
import re
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
STATUS = 'Available on Google Play'
STALE = re.compile(
    r'coming soon|in development|not yet available|preparing for google play|'
    r'public play listing unavailable|no public download|changes in review|'
    r'no store release|being prepared for google play|submitted to google play|'
    r'before (?:public )?release|release preparation is underway', re.I)

@lru_cache(maxsize=1)
def listings():
    return json.loads((ROOT / 'data/play-availability.json').read_text())

def _plain(value):
    return ' '.join(value.split())

def _replace(value, entry):
    replacements = {_plain(r['old']): r['new'] for r in entry['replacements']}
    if _plain(value) in replacements:
        return replacements[_plain(value)]
    for old, new in [
        ('Bluetooth play is still being tested before release.',
         'Use matching versions of the game on two nearby Android phones.'),
        ('Submitted to Google Play', STATUS),
    ]:
        value = value.replace(old, new)
    return value

def _rewrite_schema(value, entry):
    if isinstance(value, list):
        return [_rewrite_schema(v, entry) for v in value]
    if isinstance(value, dict):
        result = {k: _rewrite_schema(v, entry) for k, v in value.items()}
        types = result.get('@type', [])
        types = [types] if isinstance(types, str) else types
        if any(t in types for t in ['SoftwareApplication', 'MobileApplication', 'WebPage']):
            result['description'] = entry['description']
        return result
    return _replace(value, entry) if isinstance(value, str) else value

def _apps(value):
    if isinstance(value, dict):
        types = value.get('@type', [])
        types = [types] if isinstance(types, str) else types
        if any(t in types for t in ['SoftwareApplication', 'MobileApplication']):
            yield value
        for v in value.values():
            yield from _apps(v)
    elif isinstance(value, list):
        for v in value:
            yield from _apps(v)

def homepage_entry(markup):
    """Keep every non-selected card's original bytes, links and status."""
    soup = BeautifulSoup(markup, 'html.parser')
    product = next((a for a in soup.find_all('a', href=True)
                    if a['href'].strip('/') in listings()
                    and a['href'].startswith('/')), None)
    if product is None:
        return markup
    slug = product['href'].strip('/')
    entry = listings()[slug]
    state = product.select_one('.app-state')
    if state is None:
        state = soup.new_tag('span', attrs={'class': 'app-state'})
        product.find('h3').parent.append(state)
    state.string = STATUS
    # A sibling link avoids invalid nested anchors in the clickable product card.
    if soup.select_one('.app-store-link') is None:
        block = soup.new_tag('div', attrs={'class': 'app-store-link',
                                          'style': 'margin: -8px 0 18px 78px'})
        link = soup.new_tag('a', href=entry['url'], attrs={
            'aria-label': f'Get {entry["name"]} on Google Play'})
        link.string = 'Get it on Google Play ↗'
        block.append(link)
        soup.find('li').append(block)
    return str(soup)

def refresh_homepage(document):
    return re.sub(r'<li\b[^>]*data-category=.*?</li>',
                  lambda m: homepage_entry(m.group(0)), document, flags=re.S)

def apply_play_availability(path, document):
    """Apply current release facts only to an exact product route or home."""
    if path == '/':
        return refresh_homepage(document)
    entry = listings().get(path.strip('/'))
    if entry is None:
        return document
    soup = BeautifulSoup(document, 'html.parser')
    main = soup.find('main')
    if main is None:
        raise ValueError(f'{path}: missing main content')
    for node in list(main.select('p, h2, h3, figcaption')):
        original = node.get_text(' ', strip=True)
        updated = _replace(original, entry)
        if updated != original:
            if updated:
                node.clear()
                node.append(updated)
            else:
                node.decompose()
    for image in main.find_all('img', alt=True):
        image['alt'] = _replace(image['alt'], entry)
    if main.select_one('.play-download') is None:
        action = soup.new_tag('p', attrs={'class': 'play-download'})
        link = soup.new_tag('a', href=entry['url'], attrs={
            'class': 'button', 'aria-label': f'Get {entry["name"]} on Google Play'})
        link.string = 'Get it on Google Play'
        action.append(link)
        main.find('h1').insert_after(action)
    for meta in soup.find_all('meta'):
        if meta.get('name') in ['description', 'twitter:description'] or meta.get('property') == 'og:description':
            meta['content'] = entry['description']
        elif meta.has_attr('content'):
            meta['content'] = _replace(meta['content'], entry)
    schemas = []
    for script in soup.select('script[type="application/ld+json"]'):
        data = _rewrite_schema(json.loads(script.string or script.get_text()), entry)
        schemas.append((script, data))
    applications = [app for _, data in schemas for app in _apps(data)]
    if not applications:
        app = {'@context': 'https://schema.org', '@type': 'SoftwareApplication',
               'name': entry['name'], 'url': 'https://tripperdeelabs.com' + path,
               'applicationCategory': ('UtilitiesApplication' if path == '/just-remind-me/'
                                       else 'LifestyleApplication' if path == '/moments/'
                                       else 'GameApplication'),
               'operatingSystem': 'Wear OS' if path == '/moments/' else 'Android',
               'publisher': {'@id': 'https://tripperdeelabs.com/#studio'}}
        script = soup.new_tag('script', type='application/ld+json')
        soup.head.append(script)
        schemas.append((script, app))
        applications.append(app)
    for app in applications:
        app.update(description=entry['description'], downloadUrl=entry['url'],
                   installUrl=entry['url'], isAccessibleForFree=float(entry['price']) == 0,
                   offers={'@type': 'Offer', 'url': entry['url'],
                           'price': entry['price'], 'priceCurrency': entry['price_currency'],
                           'availability': 'https://schema.org/InStock'})
    for script, data in schemas:
        script.string = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
    return str(soup)

def check_product(slug, document):
    entry = listings()[slug]
    soup = BeautifulSoup(document, 'html.parser')
    assert soup.select_one(f'main a[href="{entry["url"]}"]'), f'{slug}: missing listing link'
    assert STATUS.lower() in soup.get_text(' ', strip=True).lower(), f'{slug}: missing availability'
    assert not STALE.search(document), f'{slug}: outdated availability: {STALE.search(document).group()}'
    for script in soup.select('script[type="application/ld+json"]'):
        json.loads(script.string or script.get_text())
    for prop, attr in [('description', 'name'), ('og:description', 'property'), ('twitter:description', 'name')]:
        assert soup.find('meta', attrs={attr: prop})['content'] == entry['description'], f'{slug}: {prop}'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    for slug in listings():
        target = ROOT / slug / 'index.html'
        text = target.read_text()
        if args.write:
            text = apply_play_availability('/' + slug + '/', text)
            target.write_text(text)
        check_product(slug, text)
    home = ROOT / 'index.html'
    if args.write:
        home.write_text(refresh_homepage(home.read_text()))
    print(f'{len(listings())} product pages checked; no publication performed.')
