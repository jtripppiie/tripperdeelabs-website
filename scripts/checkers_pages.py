"""Published Checkers pages. Source prose: data/checkers-pages.json; real emulator images.
Run directly for a scoped update without regenerating unrelated product pages.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
STYLE='''<style>.checkers-page{background:#fff6e6;color:#153f66;border:1px solid #dbcbaa;border-radius:28px;padding:clamp(20px,4vw,42px);margin:28px 0;line-height:1.7}.checkers-page h1{color:#b9283a;font-size:clamp(2.2rem,6vw,4.5rem);line-height:1.1}.checkers-page h1::first-line{color:#b9283a}.checkers-page h2,.checkers-page strong{color:#153f66}.checkers-page h2{margin-top:28px}.checkers-page a{color:#1459a4}.checkers-page p{max-width:75ch}.checkers-page .eyebrow{color:#8f2536}.checkers-tagline{font-size:1.5rem;font-weight:600}.checkers-page .card{background:#fff;border:1px solid #dbcbaa;border-radius:24px;padding:clamp(16px,3vw,28px);margin:24px 0}.checkers-page .gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:24px}.checkers-page figure{margin:0}.checkers-page img{display:block;width:100%;height:auto;border-radius:18px}.checkers-page figcaption{font-size:1rem;padding:12px 0}.checkers-links{display:flex;flex-wrap:wrap;gap:16px 24px;margin:24px 0}.checkers-page ol{padding-left:24px}</style>'''
NAV='<nav class="checkers-links" aria-label="Tabletop Checkers"><a href="/checkers/">Tabletop Checkers</a><a href="/checkers/privacy/">Privacy policy</a><a href="/checkers/support/">Support</a></nav>'
HOME='<!-- Checkers coming-soon entry --><section><h2>Tabletop Checkers — Coming soon</h2><p>A wooden checkerboard, nearby Bluetooth matches, three solo levels and pass-and-play. <a href="/checkers/">Explore Tabletop Checkers</a> · <a href="/checkers/privacy/">Privacy</a> · <a href="/checkers/support/">Support</a></p></section>'
def build(page):
 for slug,entry in json.loads((ROOT/'data/checkers-pages.json').read_text()).items():
  route='/checkers/'+(slug+'/' if slug else '')
  page(route,entry['title'],entry['description'],STYLE+'<section class="checkers-page">'+NAV+entry['body']+'</section>','https://tripperdeelabs.com/assets/apps/checkers/game.webp')
  p=ROOT/route.strip('/')/'index.html';doc=p.read_text()
  if 'class="skip-link"' not in doc:doc=doc.replace('<body>','<body><a class="skip-link" href="#main-content">Skip to main content</a>')
  doc=doc.replace('<main class="wrap">','<main id="main-content" tabindex="-1" class="wrap">');p.write_text(doc)
 p=ROOT/'index.html';doc=p.read_text()
 if '<!-- Checkers coming-soon entry -->' not in doc:
  assert '<section id="about">' in doc
  p.write_text(doc.replace('<section id="about">',HOME+'<section id="about">',1))
 p=ROOT/'privacy/apps/index.html';doc=p.read_text()
 if 'href="/checkers/privacy/"' not in doc:p.write_text(doc.replace('</main>','<section><h2>Tabletop Checkers</h2><p><a href="/checkers/privacy/">Tabletop Checkers privacy policy</a> — local games, Bluetooth, planned ads and purchases.</p></section></main>',1))
 p=ROOT/'llms.txt';doc=p.read_text()
 if 'https://tripperdeelabs.com/checkers/' not in doc:p.write_text(doc+'\n- [Tabletop Checkers](https://tripperdeelabs.com/checkers/): Coming-soon Android Bluetooth checkers, solo and pass-and-play. [Privacy](https://tripperdeelabs.com/checkers/privacy/) · [Support](https://tripperdeelabs.com/checkers/support/).\n')
 p=ROOT/'sitemap.xml';doc=p.read_text()
 for route in ['checkers/','checkers/privacy/','checkers/support/']:
  url='https://tripperdeelabs.com/'+route
  if '<loc>'+url+'</loc>' not in doc:doc=doc.replace('</urlset>','  <url><loc>'+url+'</loc></url>\n</urlset>')
 p.write_text(doc)
if __name__=='__main__':
 from page_template import page
 build(page)
