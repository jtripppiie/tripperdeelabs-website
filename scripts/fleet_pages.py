"""Published Fleet Battles pages. Source prose: data/fleet-pages.json; real emulator images.
Run directly for a scoped update without regenerating unrelated product pages.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
STYLE='''<style>.fleet-page{background:#fff6e6;color:#153f66;border:1px solid #dbcbaa;border-radius:28px;padding:clamp(20px,4vw,42px);margin:28px 0;line-height:1.7}.fleet-page h1{color:#126c7b;font-size:clamp(2.2rem,6vw,4.5rem);line-height:1.1}.fleet-page h1::first-line{color:#126c7b}.fleet-page h2,.fleet-page strong{color:#153f66}.fleet-page h2{margin-top:28px}.fleet-page a{color:#1459a4}.fleet-page p{max-width:75ch}.fleet-page .eyebrow{color:#126c7b}.fleet-tagline{font-size:1.5rem;font-weight:600}.fleet-page .card{background:#fff;border:1px solid #dbcbaa;border-radius:24px;padding:clamp(16px,3vw,28px);margin:24px 0}.fleet-page .gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:24px}.fleet-page figure{margin:0}.fleet-page img{display:block;width:100%;height:auto;border-radius:18px}.fleet-page figcaption{font-size:1rem;padding:12px 0}.fleet-links{display:flex;flex-wrap:wrap;gap:16px 24px;margin:24px 0}.fleet-page ol{padding-left:24px}</style>'''
NAV='<nav class="fleet-links" aria-label="Fleet Battles"><a href="/fleet-battles/">Fleet Battles</a><a href="/fleet-battles/privacy/">Privacy policy</a><a href="/fleet-battles/support/">Support</a></nav>'
HOME='<!-- Fleet Battles coming-soon entry --><section><h2>Fleet Battles — Coming soon</h2><p>Hidden fleets, Classic and Quick oceans, nearby Bluetooth matches and three solo rivals. <a href="/fleet-battles/">Explore Fleet Battles</a> · <a href="/fleet-battles/privacy/">Privacy</a> · <a href="/fleet-battles/support/">Support</a></p></section>'
def build(page):
 for slug,entry in json.loads((ROOT/'data/fleet-pages.json').read_text()).items():
  route='/fleet-battles/'+(slug+'/' if slug else '')
  page(route,entry['title'],entry['description'],STYLE+'<section class="fleet-page">'+NAV+entry['body']+'</section>','https://tripperdeelabs.com/assets/apps/fleet-battles/game.webp')
  p=ROOT/route.strip('/')/'index.html';doc=p.read_text()
  if 'class="skip-link"' not in doc:doc=doc.replace('<body>','<body><a class="skip-link" href="#main-content">Skip to main content</a>')
  doc=doc.replace('<main class="wrap">','<main id="main-content" tabindex="-1" class="wrap">');p.write_text(doc)
 p=ROOT/'index.html';doc=p.read_text()
 if '<!-- Fleet Battles coming-soon entry -->' not in doc:
  assert '<section id="about">' in doc
  p.write_text(doc.replace('<section id="about">',HOME+'<section id="about">',1))
 p=ROOT/'privacy/apps/index.html';doc=p.read_text()
 if 'href="/fleet-battles/privacy/"' not in doc:p.write_text(doc.replace('</main>','<section><h2>Fleet Battles</h2><p><a href="/fleet-battles/privacy/">Fleet Battles privacy policy</a> — local games, Bluetooth, planned ads and purchases.</p></section></main>',1))
 p=ROOT/'llms.txt';doc=p.read_text()
 if 'https://tripperdeelabs.com/fleet-battles/' not in doc:p.write_text(doc+'\n- [Fleet Battles](https://tripperdeelabs.com/fleet-battles/): Coming-soon Android naval game with hidden fleets, Bluetooth and three solo rivals. [Privacy](https://tripperdeelabs.com/fleet-battles/privacy/) · [Support](https://tripperdeelabs.com/fleet-battles/support/).\n')
 p=ROOT/'sitemap.xml';doc=p.read_text()
 for route in ['fleet-battles/','fleet-battles/privacy/','fleet-battles/support/']:
  url='https://tripperdeelabs.com/'+route
  if '<loc>'+url+'</loc>' not in doc:doc=doc.replace('</urlset>','  <url><loc>'+url+'</loc></url>\n</urlset>')
 p.write_text(doc)
if __name__=='__main__':
 from page_template import page
 build(page)
