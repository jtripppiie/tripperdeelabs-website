"""Pocket Putt product/privacy/support. Maintained copy: data/pocket-putt-pages.json.
Run directly for a scoped rebuild; no other product pages are regenerated.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
STYLE='<style>.putt-page{max-width:880px;margin:36px auto;line-height:1.7}.putt-page h1{font-size:clamp(2rem,6vw,3.4rem);line-height:1.1}.putt-page img{max-width:100%;height:auto;border-radius:20px}.putt-page figure{margin:24px 0}.putt-page figcaption{font-size:.85rem}.putt-page h2{margin-top:2rem}.putt-links{display:flex;flex-wrap:wrap;gap:12px 24px;margin:24px 0}</style>'
NAV='<nav class="putt-links" aria-label="Pocket Putt"><a href="/pocket-putt/">Pocket Putt</a><a href="/pocket-putt/privacy/">Privacy policy</a><a href="/pocket-putt/support/">Support</a></nav>'
def build(page):
 for slug,entry in json.loads((ROOT/'data/pocket-putt-pages.json').read_text()).items():
  route='/pocket-putt/'+(slug+'/' if slug else '')
  page(route,entry['title'],entry['description'],STYLE+'<article class="putt-page">'+entry['body']+NAV+'</article>','https://tripperdeelabs.com/assets/apps/pocket-putt/feature.png')
  p=ROOT/route.strip('/')/'index.html';s=p.read_text()
  if 'class="skip-link"' not in s:s=s.replace('<body class="studio-site">','<body class="studio-site"><a class="skip-link" href="#main-content">Skip to main content</a>')
  s=s.replace('<main class="wrap">','<main id="main-content" tabindex="-1" class="wrap">');p.write_text(s)
 p=ROOT/'privacy/apps/index.html';s=p.read_text()
 if 'href="/pocket-putt/privacy/"' not in s:
  s=s.replace('</ul>','<li><a href="/pocket-putt/privacy/">Pocket Putt privacy policy</a></li></ul>',1);p.write_text(s)
 p=ROOT/'llms.txt';s=p.read_text()
 if 'https://tripperdeelabs.com/pocket-putt/' not in s:
  p.write_text(s+'\n- [Pocket Putt](https://tripperdeelabs.com/pocket-putt/): Coming-soon Android mini golf with 18 holes, offline Bluetooth, pass-and-play and solo. [Privacy](https://tripperdeelabs.com/pocket-putt/privacy/) · [Support](https://tripperdeelabs.com/pocket-putt/support/).\n')
 p=ROOT/'sitemap.xml';s=p.read_text()
 for route in ['pocket-putt/','pocket-putt/privacy/','pocket-putt/support/']:
  url='https://tripperdeelabs.com/'+route
  if '<loc>'+url+'</loc>' not in s:s=s.replace('</urlset>','  <url><loc>'+url+'</loc></url>\n</urlset>')
 p.write_text(s)
if __name__=='__main__':
 from page_template import page
 build(page)
