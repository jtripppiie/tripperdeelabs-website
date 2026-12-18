"""Prepared Bluetooth Chess pages. Source prose: data/chess-pages.json; real emulator images.
Run directly for a scoped update without regenerating unrelated product pages.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
STYLE='''<style>.chess-page{background:#111e2a;color:#f7efdc;border:1px solid #38505c;border-radius:28px;padding:clamp(20px,4vw,42px);margin:28px 0;line-height:1.7}.chess-page h1{color:#dfb978;font-size:clamp(2.2rem,6vw,4.5rem);line-height:1.1}.chess-page h1::first-line{color:#dfb978}.chess-page h2,.chess-page strong{color:#f7efdc}.chess-page h2{margin-top:28px}.chess-page a{color:#efcc8f}.chess-page p{max-width:75ch}.chess-page .eyebrow{color:#dfb978}.chess-tagline{font-size:1.5rem;font-weight:600}.chess-page .card{background:#223441;border:1px solid #38505c;border-radius:24px;padding:clamp(16px,3vw,28px);margin:24px 0}.chess-page .gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:24px}.chess-page figure{margin:0}.chess-page img{display:block;width:100%;height:auto;border-radius:18px}.chess-page figcaption{font-size:1rem;padding:12px 0}.chess-links{display:flex;flex-wrap:wrap;gap:16px 24px;margin:24px 0}.chess-page ol{padding-left:24px}</style>'''
NAV='<nav class="chess-links" aria-label="Bluetooth Chess"><a href="/bluetooth-chess/">Bluetooth Chess</a><a href="/bluetooth-chess/privacy/">Privacy policy</a><a href="/bluetooth-chess/support/">Support</a></nav>'
HOME='<!-- Bluetooth Chess coming-soon entry --><section><h2>Bluetooth Chess — Coming soon</h2><p>Nearby Bluetooth chess, same-phone pass &amp; play and three computer levels. <a href="/bluetooth-chess/">Explore Bluetooth Chess</a> · <a href="/bluetooth-chess/privacy/">Privacy</a> · <a href="/bluetooth-chess/support/">Support</a></p></section>'
def build(page):
 for slug,entry in json.loads((ROOT/'data/chess-pages.json').read_text()).items():
  route='/bluetooth-chess/'+(slug+'/' if slug else '')
  page(route,entry['title'],entry['description'],STYLE+'<section class="chess-page">'+NAV+entry['body']+'</section>','https://tripperdeelabs.com/assets/apps/bluetooth-chess/game.webp')
  p=ROOT/route.strip('/')/'index.html';doc=p.read_text()
  if 'class="skip-link"' not in doc:doc=doc.replace('<body>','<body><a class="skip-link" href="#main-content">Skip to main content</a>')
  doc=doc.replace('<main class="wrap">','<main id="main-content" tabindex="-1" class="wrap">');p.write_text(doc)
 p=ROOT/'index.html';doc=p.read_text()
 if '<!-- Bluetooth Chess coming-soon entry -->' not in doc:
  assert '<section id="about">' in doc
  p.write_text(doc.replace('<section id="about">',HOME+'<section id="about">',1))
 p=ROOT/'privacy/apps/index.html';doc=p.read_text()
 if 'href="/bluetooth-chess/privacy/"' not in doc:p.write_text(doc.replace('</main>','<section><h2>Bluetooth Chess</h2><p><a href="/bluetooth-chess/privacy/">Bluetooth Chess privacy policy</a> — local games, Bluetooth, ads and purchases.</p></section></main>',1))
 p=ROOT/'llms.txt';doc=p.read_text()
 if 'https://tripperdeelabs.com/bluetooth-chess/' not in doc:p.write_text(doc+'\n- [Bluetooth Chess](https://tripperdeelabs.com/bluetooth-chess/): Coming-soon Android chess game with Bluetooth, pass & play and three computer levels. [Privacy](https://tripperdeelabs.com/bluetooth-chess/privacy/) · [Support](https://tripperdeelabs.com/bluetooth-chess/support/).\n')
 p=ROOT/'sitemap.xml';doc=p.read_text()
 for route in ['bluetooth-chess/','bluetooth-chess/privacy/','bluetooth-chess/support/']:
  url='https://tripperdeelabs.com/'+route
  if '<loc>'+url+'</loc>' not in doc:doc=doc.replace('</urlset>','  <url><loc>'+url+'</loc></url>\n</urlset>')
 p.write_text(doc)
if __name__=='__main__':
 from page_template import page
 build(page)
