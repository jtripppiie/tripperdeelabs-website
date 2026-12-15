from pathlib import Path
from bs4 import BeautifulSoup
from PIL import Image
from urllib.parse import urlsplit,unquote
import json,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1];apps=json.loads((root/'data/apps.json').read_text());errors=[]
def check(ok,msg):
 if not ok:errors.append(msg)
# Generated landing pages must retain the shared analytics entry point.
# Policy pages with an explicit no-analytics promise are intentionally excluded.
landing_pages=['math-sprint-castle/index.html','index.html','wear-os/index.html','alaska-gold-run/index.html','moments/index.html']+[a['slug']+'/index.html' for a in apps]
for rel in landing_pages:
 soup=BeautifulSoup((root/rel).read_text(),'html.parser')
 loaders=soup.select('script[src="/cookie-consent.js"]')
 check(len(loaders)==1 and loaders[0].has_attr('defer'),rel+' missing/duplicate analytics loader or missing defer')
 check(not soup.select('script[src*="googletagmanager.com"]'),rel+' duplicates the shared Analytics loader with a direct Google tag')
check("var GA_ID = 'G-77H5RENPZ3';" in (root/'cookie-consent.js').read_text(),'unexpected Analytics measurement ID')

alias=BeautifulSoup((root/"garmin/index.html").read_text(),"html.parser")
check("noindex" in alias.select_one('meta[name="robots"]')["content"],"legacy URL noindex")
check(alias.select_one('link[rel="canonical"]')["href"]=="https://tripperdeelabs.com/wear-os/","legacy canonical")
check("url=/wear-os/" in alias.select_one('meta[http-equiv="refresh"]')["content"],"legacy redirect")
titles=set();descriptions=set()
for a in apps:
 slug=a['slug'];p=root/slug/'index.html';s=BeautifulSoup(p.read_text(),'html.parser')
 check(len(s.select('h1'))==1,slug+' H1')
 title=s.title.text;desc=s.select_one('meta[name="description"]')['content']
 check(title not in titles,slug+' duplicate title');titles.add(title)
 check(desc not in descriptions,slug+' duplicate description');descriptions.add(desc)
 data=json.loads(s.select_one('script[type="application/ld+json"]').string)
 data=next((x for x in data.get('@graph',[data]) if x.get('@type')=='SoftwareApplication'))
 if a.get('status')=='maintenance':
  check('offers' not in data,slug+' maintenance purchase offer')
  check('Under maintenance' in s.get_text(),slug+' maintenance label')
 elif slug=='parked':check('offers' not in data and 'current regional pricing' in s.get_text(),slug+' Play-managed price')
 else:check(data['offers']['price']==a['price'],slug+' price')
 check(data['operatingSystem']==a['os'],slug+' OS')
 if a.get('status')!='maintenance':check(s.select_one(f'a[href="{a["play"]}"]') is not None,slug+' Play link')
 check(s.select_one(f'a[href="{a["privacy"]}"]') is not None,slug+' privacy link')
 check(Image.open(root/'assets/apps'/slug/'social.png').size==(1200,630),slug+' social dimensions')
 for i in range(len(a['screenshotSources'])):Image.open(root/'assets/apps'/slug/f'screenshot-{i+1}.png').verify()
 # Connectivity limits are verified as full sentences in SEO checks; the word
 # offline alone is not evidence of a misleading claim (cached reports are valid).
for p in root.rglob('*.html'):
 s=BeautifulSoup(p.read_text(),'html.parser');check(len(s.select('link[rel="canonical"]'))==1,str(p)+' canonical')
 for link in s.select('a[href^="mailto:"]'):
  expected_email = 'feedback@tripperdeelabs.com' if p.relative_to(root).as_posix() == 'tracker/privacy/index.html' else 'tripperdeelabs@gmail.com'
  check(link['href'][7:].split('?')[0]==expected_email,str(p)+' unexpected email recipient')
 for tag,attr in [('a','href'),('img','src'),('link','href'),('script','src')]:
  for node in s.select(f'{tag}[{attr}]'):
   url=urlsplit(node[attr])
   if url.scheme or url.netloc or not url.path:continue
   dest=root/unquote(url.path.lstrip('/')) if url.path.startswith('/') else p.parent/unquote(url.path)
   check(dest.exists(),f'{p.relative_to(root)} missing {url.path}')
urls=[e.text for e in ET.parse(root/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
for a in apps:check('https://tripperdeelabs.com/'+a['slug']+'/' in urls,a['slug']+' sitemap')
check('Sitemap: https://tripperdeelabs.com/sitemap.xml' in (root/'robots.txt').read_text(),'robots sitemap')
check(not list(root.rglob('*.apk')),'APK published')
print('\n'.join(errors) if errors else f'PASS: {len(apps)} catalog app pages (including maintenance);  metadata, offers, screenshots, social cards, local links, sitemap and APK removal.')
raise SystemExit(bool(errors))
