"""Captain Quack: Blackwater policy; required privacy publication only."""
from pathlib import Path
from page_template import page

ROOT = Path(__file__).resolve().parents[1]
URL = '/captain-quack-blackwater/privacy/'
BODY = '''<style>.prose{max-width:800px;padding-bottom:40px}.prose code{overflow-wrap:anywhere}</style>
<article class="prose"><h1>Captain Quack: Blackwater privacy policy</h1>
<p>Effective January 1, 2027 · TripperDeeLabs</p>
<p>This policy covers Captain Quack: Blackwater, Android package <code>com.tripperdeelabs.captainquackblackwater</code>, including version 1.8.2 and later versions with the same data practices. This is a separate game from Captain Quack: Cosmic Adventures.</p>
<h2>Offline gameplay and local records</h2>
<p>Blackwater is a single-player offline adventure. It does not require an account, connect to a game server, show ads, or include analytics or in-app purchases. The game does not request location, contacts, camera, microphone, Bluetooth or shared-storage access.</p>
<p>The app stores mission checkpoints, a previous-checkpoint backup, recovered damaged-checkpoint copies, story choices, discoveries, equipment and control/sound preferences in its private device storage. These records support continuing a mission, recovering a checkpoint and remembering your settings. The game does not send them to TripperDeeLabs. Computer Watch and Numbered Review do not overwrite your mission save.</p>
<h2>Device backup and deletion</h2>
<p>Android backup and device transfer are allowed. Depending on your device, account and system settings, Android or your device provider may back up or transfer app storage under their own privacy practices. This is separate from the game's local previous-checkpoint backup. TripperDeeLabs does not operate a cloud-save service, receive these backups or guarantee their restoration.</p>
<p>Local records remain until replaced by gameplay, cleared in Android app-storage settings or removed with the app. Clearing storage can permanently remove progress. Starting a new mission replaces the current mission after confirmation; it is not a complete deletion of every setting or retained recovery copy. Manage system backups separately in your device/account settings. There is no game account to delete, and TripperDeeLabs cannot remotely recover or erase your device's local records.</p>
<h2>Paid download</h2>
<p>The planned Google Play release is a paid download with a US base price of $2.99, with no ads, subscriptions or in-app purchases. Google Play shows the actual local price, processes payment and manages purchase history and reinstall eligibility under its own terms. TripperDeeLabs does not receive your payment-card details. Google may make order and transaction reports available to the developer for sales administration, refunds, accounting or support. Payment records are handled under Google Play's policies and applicable recordkeeping requirements.</p>
<h2>Privacy links and voluntary support</h2>
<p>Privacy &amp; Support opens this policy in your chosen browser or an email draft in your chosen email app. The game does not attach progress, diagnostics, device identifiers or files. You decide what to include and whether to send an email. Your browser/email provider handles that activity under its own settings and policies.</p>
<p>If you email us, we receive your email address and the information you include. We use correspondence to answer your request and retain it only as needed for support and legitimate recordkeeping. You may request deletion of support correspondence at the address below. Please do not send passwords, payment-card details or unnecessary personal information.</p>
<h2>Website and platform services</h2>
<p>Visiting a website may disclose connection information such as your IP address to its hosting provider. This policy page contains no advertising or analytics scripts. Other pages on the studio website are covered by the <a href="/privacy/">website privacy policy</a>. Google Play and Android operate under <a href="https://policies.google.com/privacy">Google's privacy policy</a> and your applicable device-provider settings.</p>
<h2>Contact and changes</h2>
<p>Contact TripperDeeLabs at <a href="mailto:tripperdeelabs@gmail.com">tripperdeelabs@gmail.com</a> for privacy or support questions. We will update this page and its effective date if the game's data practices change.</p></article>'''

def build():
    page(URL, 'Captain Quack: Blackwater privacy policy',
         'Offline adventure, local checkpoints, Android backup, paid download and voluntary support.', BODY)
    destination = ROOT / URL.strip('/') / 'index.html'
    html = destination.read_text().replace('<script defer src="/cookie-consent.js"></script>', '')
    html = html.replace('<body class="studio-site">', '<body class="studio-site"><a class="skip-link" href="#main-content">Skip to main content</a>')
    html = html.replace('<main class="wrap">', '<main class="wrap" id="main-content" tabindex="-1">')
    destination.write_text(html)
    sitemap = ROOT / 'sitemap.xml'
    text = sitemap.read_text()
    absolute = 'https://tripperdeelabs.com' + URL
    if absolute not in text:
        sitemap.write_text(text.replace('</urlset>', '  <url><loc>' + absolute + '</loc></url>\n</urlset>'))
    directory = ROOT / 'privacy/apps/index.html'
    text = directory.read_text()
    if 'href="' + URL + '"' not in text:
        directory.write_text(text.replace('</main>', '<section class="prose"><h2>Captain Quack: Blackwater</h2><p><a href="' + URL + '">Blackwater privacy policy</a> — offline adventure, local checkpoints and paid download.</p></section></main>'))

if __name__ == '__main__':
    build()
