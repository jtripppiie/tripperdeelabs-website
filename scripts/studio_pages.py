"""Studio homepage and shared navigation. Run after the product generators.
Copy: data/studio-directory.json. Existing product and policy bodies are preserved.
"""
from pathlib import Path
from html import escape as E
import json,re
from page_template import page, accessible_galleries
ROOT=Path(__file__).resolve().parents[1]
HEADER='''<header class="site-header"><nav class="nav wrap" aria-label="Main navigation"><a class="brand" href="/"><img class="brand-logo" src="/assets/tripperdeelabs-logo.png" width="44" height="44" alt="">TripperDeeLabs</a><div class="links"><a href="/#apps">Apps &amp; games</a><a href="/watch-faces/">Watch faces</a><a href="/#about">About</a><a href="/feedback/">Support</a></div></nav></header>'''
FOOTER='''<footer class="studio-footer"><div class="wrap"><div class="studio-footer-main"><div class="studio-footer-brand"><a href="/">TripperDeeLabs</a><p>Android apps, games and watch faces by Jeremey.</p></div><nav class="studio-footer-nav" aria-label="Footer navigation"><a href="/#apps">All apps</a><a href="/wear-os/">Wear OS</a><a href="/feedback/">Support</a><a href="/privacy/">Website privacy</a><a href="/privacy/apps/">App privacy policies</a></nav></div><div class="studio-footer-bottom"><span>© 2026 TripperDeeLabs<br>Google Play and the Google Play logo are trademarks of Google LLC.</span><a href="mailto:tripperdeelabs@gmail.com">tripperdeelabs@gmail.com</a></div></div></footer>'''

def build():
 apps=json.loads((ROOT/'data/studio-directory.json').read_text())
 # A few useful starting points; every remaining product stays in the directory.
 order=['clap-counter','moto-thrash','tank-wars','parked','local-lore','salmon-tracker','bluetooth-racing','fourlink','kenai-fishing-report','dive-watch','bluetooth-pool','private-eyes']
 apps.sort(key=lambda a:(order.index(a['slug']) if a['slug'] in order else len(order),a['name'].casefold()))
 body='''<div class="studio-home">
 <section class="studio-intro" aria-labelledby="intro-title">
 <div class="intro-copy"><p class="studio-kicker">Hello from TripperDeeLabs</p>
 <h1 id="intro-title">I make games.<br>And useful<br><em>little apps.</em></h1>
 <p class="intro-note">I’m Jeremey, the developer behind the fox. I build Android games, phone tools and watch faces—from dirt-track racing to Alaska fishing reports.</p>
 <a class="studio-button" href="#apps">Find something to try <span aria-hidden="true">↗</span></a></div>
 <figure class="intro-game"><a href="/moto-thrash/" aria-label="Take a look at Moto Thrash"><img src="/assets/apps/moto-thrash/home-preview.webp" width="640" height="360" alt="Moto Thrash gameplay: four riders launching off a dirt ramp" fetchpriority="high"></a><figcaption><span><strong>Moto Thrash</strong> / Offline motocross</span><a href="/moto-thrash/">Take a look <span aria-hidden="true">↗</span></a></figcaption><p class="image-note">A little dirt. A lot of airtime.</p></figure>
 </section>
 <section class="studio-picks" aria-label="Two more to try">
 <a class="studio-pick" href="/clap-counter/"><img src="/assets/apps/clap-counter/icon.webp" width="72" height="72" alt=""><div><p class="studio-kicker">For your phone</p><h2>Count the claps.</h2><p>A live sound graph, a running count and saved sessions.</p><span class="pick-link">Clap Counter <span aria-hidden="true">↗</span></span></div></a>
 <a class="studio-pick" href="/kenai-fishing-report/"><img src="/assets/apps/kenai-fishing-report/icon.webp" width="72" height="72" alt=""><div><p class="studio-kicker">For your watch</p><h2>Check the river.</h2><p>Alaska fish counts and tides, with the Report Data companion.</p><span class="pick-link">Kenai Fishing Report <span aria-hidden="true">↗</span></span></div></a>
 </section>
 <section id="apps" class="studio-directory" aria-labelledby="directory-title">
 <div class="directory-heading"><div><p class="studio-kicker">The collection</p><h2 id="directory-title">What would you like to try?</h2></div><a class="watch-collection" href="/watch-faces/">See the full watch-face collection ↗</a></div>
 <div class="directory-controls" hidden><div class="category-filters" role="group" aria-label="Filter apps by type"><button type="button" data-category="all" aria-pressed="true">Everything</button><button type="button" data-category="games" aria-pressed="false">Games</button><button type="button" data-category="apps" aria-pressed="false">Phone apps</button><button type="button" data-category="watches" aria-pressed="false">Watches</button></div><div class="directory-search"><label for="app-search">Find an app</label><input id="app-search" type="search" placeholder="Name or something it does…" autocomplete="off"></div></div>
 <p id="directory-count" class="directory-count" role="status" aria-live="polite"></p>
 <ul class="studio-apps" id="app-results">'''
 for a in apps:
  icon=f'<img src="{E(a["icon"])}" width="60" height="60" loading="lazy" alt="">' if a.get('icon') else '<span class="app-initial" aria-hidden="true">'+E(a['name'][0])+'</span>'
  state=f'<span class="app-state">{E(a["status"])}</span>' if a['status'] else ''
  body+=f'<li data-category="{a["category"]}" data-search="{E(a["name"]+" "+a["description"])}"><a href="/{a["slug"]}/">{icon}<div><h3>{E(a["name"])}</h3><p>{E(a["description"])}</p>{state}</div><span class="app-arrow" aria-hidden="true">↗</span></a></li>'
 body+='''</ul><div id="directory-empty" hidden><p>No apps match that search. Try “racing”, “Bluetooth” or “watch”.</p><button type="button" id="reset-directory">Clear search &amp; filters</button></div><button type="button" id="show-all-apps" class="show-all" hidden>Show the rest of the collection ↓</button><noscript><p>All apps are listed above. Use your browser’s Find command to search this page.</p></noscript></section>
 <section id="about" class="studio-about"><div><p class="studio-kicker">Behind the fox</p><h2>One developer.<br>A few different interests.</h2></div><div><p>I’m Jeremey. TripperDeeLabs is where I put the things I build: games for a spare few minutes, tools for everyday jobs, and watch faces I like looking at.</p><p>You’ll find a mix of finished apps and projects still taking shape. Each app’s page has its screenshots, availability and privacy details.</p><p>Found something that needs fixing? Have an idea for a game? <a href="mailto:tripperdeelabs@gmail.com">Send me a note.</a></p><p class="signature">— Jeremey</p></div></section></div>'''
 page('/','Android Apps, Games and Wear OS Watch Faces','Android games, useful phone apps and Wear OS watch faces by Jeremey at TripperDeeLabs. Browse the collection, see real screenshots and get support.',body)
 home=ROOT/'index.html'
 content=home.read_text().replace('</head>','<script defer src="/studio.js"></script></head>')
 home.write_text(content)
 apply_shell()

def apply_shell():
 for p in ROOT.rglob('*.html'):
  if any(part in ['.git','drafts','play','review'] for part in p.relative_to(ROOT).parts):continue
  s=p.read_text()
  if 'class="site-header"' not in s or '/styles.css' not in s:continue
  s=re.sub(r'<header class="site-header">.*?</header>',HEADER,s,count=1,flags=re.S)
  # Some legacy pages have specialized footers; preserve those bodies.
  s=re.sub(r'<footer class="studio-footer">.*?</footer>',FOOTER,s,count=1,flags=re.S)
  if '/studio.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="/studio.css"></head>')
  if 'class="studio-site"' not in s:s=s.replace('<body>','<body class="studio-site">',1)
  if 'class="skip-link"' not in s and '<main' in s:
   s=s.replace('<body class="studio-site">','<body class="studio-site"><a class="skip-link" href="#main-content">Skip to main content</a>',1)
   s=re.sub(r'<main(?=[ >])','<main id="main-content" tabindex="-1"',s,count=1)
  p.write_text(accessible_galleries(s))

if __name__=='__main__':build()
