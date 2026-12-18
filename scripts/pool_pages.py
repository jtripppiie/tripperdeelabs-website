"""Prepared Bluetooth Pool pages. Source prose: data/pool-pages.json; real emulator images.
Run directly for a scoped update without regenerating unrelated product pages.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
STYLE='''<style>.pool-page{background:#14251d;color:#f4e6ca;border:1px solid #4c5d48;border-radius:28px;padding:clamp(20px,4vw,42px);margin:28px 0;line-height:1.7}.pool-page h1{color:#e5b976;font-size:clamp(2.2rem,6vw,4.5rem);line-height:1.1}.pool-page h1::first-line{color:#e5b976}.pool-page h2,.pool-page strong{color:#f4e6ca}.pool-page h2{margin-top:28px}.pool-page a{color:#efcc8f}.pool-page p{max-width:75ch}.pool-page .eyebrow{color:#e5b976}.pool-tagline{font-size:1.5rem;font-weight:600}.pool-page .card{background:#20382a;border:1px solid #4c5d48;border-radius:24px;padding:clamp(16px,3vw,28px);margin:24px 0}.pool-page .gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:24px}.pool-page figure{margin:0}.pool-page img{display:block;width:100%;height:auto;border-radius:18px}.pool-page figcaption{font-size:1rem;padding:12px 0}.pool-links{display:flex;flex-wrap:wrap;gap:16px 24px;margin:24px 0}.pool-page ol{padding-left:24px}</style>'''
NAV='<nav class="pool-links" aria-label="Bluetooth Pool"><a href="/bluetooth-pool/">Bluetooth Pool</a><a href="/bluetooth-pool/privacy/">Privacy policy</a><a href="/bluetooth-pool/support/">Support</a></nav>'
HOME='<!-- Bluetooth Pool coming-soon entry --><section><h2>Bluetooth Pool — Coming soon</h2><p>Green felt, nearby Bluetooth eight-ball, practice and three computer rivals. <a href="/bluetooth-pool/">Explore Bluetooth Pool</a> · <a href="/bluetooth-pool/privacy/">Privacy</a> · <a href="/bluetooth-pool/support/">Support</a></p></section>'
def build(page):
 for slug,entry in json.loads((ROOT/'data/pool-pages.json').read_text()).items():
  route='/bluetooth-pool/'+(slug+'/' if slug else '')
  page(route,entry['title'],entry['description'],STYLE+'<section class="pool-page">'+NAV+entry['body']+'</section>','https://tripperdeelabs.com/assets/apps/bluetooth-pool/game.webp')
  p=ROOT/route.strip('/')/'index.html';doc=p.read_text()
  if 'class="skip-link"' not in doc:doc=doc.replace('<body>','<body><a class="skip-link" href="#main-content">Skip to main content</a>')
  doc=doc.replace('<main class="wrap">','<main id="main-content" tabindex="-1" class="wrap">');p.write_text(doc)
 p=ROOT/'index.html';doc=p.read_text()
 if '<!-- Bluetooth Pool coming-soon entry -->' not in doc:
  assert '<section id="about">' in doc
  p.write_text(doc.replace('<section id="about">',HOME+'<section id="about">',1))
 p=ROOT/'privacy/apps/index.html';doc=p.read_text()
 if 'href="/bluetooth-pool/privacy/"' not in doc:p.write_text(doc.replace('</main>','<section><h2>Bluetooth Pool</h2><p><a href="/bluetooth-pool/privacy/">Bluetooth Pool privacy policy</a> — local games, Bluetooth, planned ads and purchases.</p></section></main>',1))
 p=ROOT/'llms.txt';doc=p.read_text()
 if 'https://tripperdeelabs.com/bluetooth-pool/' not in doc:p.write_text(doc+'\n- [Bluetooth Pool](https://tripperdeelabs.com/bluetooth-pool/): Coming-soon Android eight-ball game with Bluetooth, practice and three computer rivals. [Privacy](https://tripperdeelabs.com/bluetooth-pool/privacy/) · [Support](https://tripperdeelabs.com/bluetooth-pool/support/).\n')
 p=ROOT/'sitemap.xml';doc=p.read_text()
 for route in ['bluetooth-pool/','bluetooth-pool/privacy/','bluetooth-pool/support/']:
  url='https://tripperdeelabs.com/'+route
  if '<loc>'+url+'</loc>' not in doc:doc=doc.replace('</urlset>','  <url><loc>'+url+'</loc></url>\n</urlset>')
 p.write_text(doc)
if __name__=='__main__':
 from page_template import page
 build(page)
