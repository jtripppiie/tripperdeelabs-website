# TripperDeeLabs website

Static GitHub Pages site for https://tripperdeelabs.com, published from main at the repository root.

## Catalog

Historical baseline: 16 public Google Play listings were verified on October 23, 2026 using the US English storefront. See the October 26 rollout below for current availability and prices. `data/apps.json` retains listing URLs, observed prices, icon and screenshot source URLs, and listing descriptions. Pages use editorial summaries in `scripts/build_catalog.py`. Recheck the listings before changing availability, prices, compatibility or features.

Alaska Gold Run has a full homepage game card and SEO page. The owner confirmed Play Console status ‘Changes in review,’ last updated October 24, 2026, for com.tripperdeelabs.alaskagoldrun. Its public listing is not available yet. Real desktop gameplay captures come from the release-preparation assets; see assets/apps/alaska-gold-run/provenance.json. Moments remains a development preview. Do not add purchase offers or label development assets as Play screenshots without a verified public listing.

Kenai Report Data is a separate Wear OS companion app, not a phone app or watch face; its page links to the existing joint Kenai privacy policy. `/wear-os/` is the canonical Wear OS category. The old `/garmin/` URL remains a noindex HTML redirect.

## November 1, 2026: SEO and Play Store corrections

- Product-first titles and headings identify released app pages; the homepage names Android apps, offline games and Wear OS watch faces.
- Navigation and sitemap use `/wear-os/` instead of `/garmin/`; the legacy path uses an HTML redirect with noindex and canonical (not HTTP 301).
- App pages already contain direct Google Play links; these were preserved.
- US listing prices rechecked for Private Eyes, Salmon Tracker, Moto Thrash and Captain Quack: $0.99. Other prices were not rechecked.
- Rebuild and test with `python3 scripts/build_catalog.py`, `python3 scripts/check_catalog.py` and `python3 scripts/check_seo.py`.

## LLM-friendly directory

The root `llms.txt` is a short Markdown guide to official product pages, Wear OS watch faces, apps under maintenance, development projects, and privacy/support information. The links are checked by `scripts/check_seo.py` against local pages and the 16-entry app catalog. Keep the directory updated when product URLs or availability change. The directory intentionally omits prices and does not override `robots.txt`. Google Search currently ignores `llms.txt` as a ranking signal; the file is for third-party tools that choose to use it.

## Build and verify

Python 3 with CairoSVG builds static pages and 1200×630 PNG social cards:

```
python3 scripts/build_catalog.py
python3 scripts/check_catalog.py
```

The checker also uses Beautiful Soup and Pillow. GitHub Pages serves the generated HTML directly; these packages are only needed when rebuilding/checking locally. Screenshots and icons are unchanged downloads from the official Play listings. The official Google Play badge is stored locally. Source URLs are in the catalog data.

The sitemap includes all public app, privacy, support and contact pages; draft pages are excluded. `robots.txt` points to the sitemap and retains the existing crawler preferences. Every HTML page has a canonical URL. Published debug APKs have been removed.

## Verification limits

SoftwareApplication JSON-LD includes verified offers, OS, category, image, author and canonical product URL. None of the fetched listings supplied aggregate ratings. Do not fabricate ratings or reviews: Google's software-app rich result requires a genuine rating/review in addition to name and price. Local checks do not substitute for Google's interactive Rich Results Test.

## Email and Search Console

Website contact links, support and privacy pages, feedback prompts, and site schema use `tripperdeelabs@gmail.com` directly. These browser `mailto:` links open the visitor's email app; they do **not** forward messages addressed to `tripperdeelabs@gmail.com`. Domain-level forwarding or an inbox for that legacy address would require separate email/DNS-provider configuration. No DNS settings are changed by this website update.

Public DNS inspection on October 23, 2026 found no MX or TXT answers; authoritative nameservers are ns-cloud-e1 through ns-cloud-e4.googledomains.com. This does not establish the registrar or the available account permissions.

No DNS records have been changed. Email routing requires the destination Gmail address and access to the actual DNS/forwarding provider. Obtain that provider's exact MX priorities/targets and any required TXT values, and show the exact additions/removals before applying them. Preserve the website's A/CNAME records.

Search Console domain verification requires an account-issued DNS token. Do not invent one. Once the account supplies its exact `google-site-verification=...` TXT value, publish it at the requested DNS name and verify in Search Console. Alternatively, an account-issued HTML verification file can verify the HTTPS URL-prefix property; it does not verify the domain property. Submit https://tripperdeelabs.com/sitemap.xml after ownership verification.

## Wonder Cascade preparation

`/wonder-cascade/privacy/` covers the current Android AdMob/UMP/Billing integration and the browser feedback preview. The privacy policy was updated October 29, 2026 for Android candidate 0.20.1, including AdMob ads, UMP consent/privacy forms and the sole Remove Ads purchase; real Play purchase testing remains pending. The policy source is `wonder-cascade/privacy/index.html`; catalog generation preserves its content. Wonder Cascade is not in the public Play catalog; `/wonder-cascade/` is an informational development-preview page. The root `app-ads.txt` contains the supplied publisher record for `pub-2800097170975983`.

`/wonder-cascade/play/` is the unlisted, noindex browser feedback preview, version 0.20.0-web.1. The latest update adds compact level recipes through stage 200, continuing seeded variations afterward, a consistent computer-run board scale, updated animations, and a smaller exported game pack (about 9 MB). It includes Strategy Stops every fifth journey level with finite gems and free undo, shorter verified late-level routes, an expanded puzzle library, optional first-clear move previews without spending a move, earned chapter celebrations, a private feedback invitation, a visual first-play introduction, clearer move feedback, puzzle-set celebrations, three daily challenges selected from a verified library with separate saves, polished puzzle cards, six Expert puzzles, responsive phone layouts and eighteen Mind Puzzles with finite gems, one-to-six-move solutions, undo, and separate mastery records. Open Play modes → Mind puzzles. Watch all 18 runs every Mind Puzzle with pause/resume and up to 28× playback; Think ahead → Watch solve starts from an individual puzzle. Computer runs keep personal progress unchanged. It uses the actual Godot game, with no ads, purchases or analytics. Its service worker is scoped to this directory and uses a Wonder Cascade-specific cache prefix. Progress stays in browser storage; feedback opens an email draft only when the player chooses. It is deliberately absent from the app grid and sitemap. Browser compatibility still depends on WebGL 2, WebAssembly, service workers and cross-origin isolation support.

Export source and reproducible staging script live in the adjacent android-chain workspace: `python3 prepare-web-preview.py --stage`. Generated files stay below GitHub's individual file limit. Run the site catalog checker and browser checks before committing updates. Never add signing credentials, APKs or AABs to the website.

## Website analytics

Google Analytics measurement ID: `G-77H5RENPZ3`. Generated home, catalog and product landing pages load `/cookie-consent.js` with `defer`. That script loads Google's tag only after the visitor accepts optional analytics; declining or withdrawing consent disables measurement. Keep this loader in `scripts/build_catalog.py`, not just generated HTML. The catalog checker verifies coverage and rejects direct Google-tag loading on these landing pages. Preserve explicit no-analytics promises on app privacy pages.

On October 26, 2026, the live homepage and Moto Thrash page were confirmed to omit the consent loader even though the live JavaScript contained the correct ID. The generator was corrected locally; a local fix alone does not establish deployment or data receipt.

After authorized publication, check the live HTML and JavaScript, then use a browser without an analytics blocker: accept analytics, visit a product page, and inspect requests to Google's `g/collect` endpoint for the correct measurement ID. Check the matching property's Realtime report; ordinary reports can take 24–48 hours. Declined visits are intentionally not measured. Never interpret the optional third-party visitor counter as the GA4 total. See [Google's troubleshooting guide](https://developers.google.com/analytics/devguides/collection/ga4/troubleshoot).

## Private Eyes guides

The expanded product page and four Android privacy guides are generated by `scripts/private_eyes_content.py`, called from `scripts/build_catalog.py`. The guides cover hiding versus encryption, removing originals, direct private capture and device-loss recovery limits. The guide index and articles are included in the sitemap; noindex previews remain excluded. Content describes current released features and does not advertise the unreleased 0.10.0 albums update. Verified locally with the catalog checker and 36 page/heading/overflow checks across phone and desktop layouts; screenshots were reviewed.

## Web SEO rollout (October 26, 2026)

The owner approved the home/Parked/Salmon Tracker direction and publication of
all pages. Canopy Quest stays in the directory with its description, features,
screenshots and privacy link intact, prominently labeled **Under maintenance**.
Its unavailable Play link and price offer are omitted. You Rush Alaska has a
coming-soon page at `/you-rush-alaska/`; the existing `/alaska-rush/privacy/`
route stays in place. Its exact product assets have not been confirmed.

The approved detailed landing pages are generated by `scripts/seo_pages.py`
from `scripts/seo_content.py` and the reviewed pilot copy in
`scripts/seo_draft_content.py`. The main catalog generator calls this renderer
before rebuilding the sitemap. Do not edit generated pages alone.

```
python3 scripts/build_catalog.py
python3 scripts/check_catalog.py
python3 scripts/check_seo.py
```

Fourteen detailed pages contain 300–600 words, matching visible FAQs and FAQPage
schema, canonical tags and compressed WebP screenshots. Available apps include
verified Play badges and SoftwareApplication offers. Wonder Cascade and Moments
have informative preview pages with labeled development screenshots; no public
Play listings, prices or purchase offers are invented. You Rush Alaska deliberately
remains a short coming-soon notice until its product assets are confirmed.

US storefront checks on October 26 found 15 catalog listings available: paid
listings show $0.50, while Local Lore, Launch Vector and Kenai Report Data are free.
Canopy Quest's known listing returns 404 and is under maintenance per the owner.
Do not interpret the old catalog total of 16 as 16 currently available apps.
`data/apps.json` records the current observed status, price and check date.

The original review artifacts remain local under ignored `drafts/seo-review/`.
They are not published. The source builder is retained for review reproducibility.
Current validation and remaining Search Console setup are recorded in
`SEO-REPORT.txt`. Publication status must be verified against GitHub Pages and
live HTML; a local build is not evidence of deployment.

Google discontinued FAQ rich results in May 2026. The requested FAQPage schema
remains useful machine-readable content, but no FAQ search enhancement, ranking,
or steady traffic is promised. See https://developers.google.com/search/updates.

Homepage app cards now use compressed, lazy-loaded real screenshot previews,
generated as `assets/apps/<app>/home-preview.webp`. Keep availability labels
visible with the imagery; You Rush Alaska has a coming-soon panel until its
product artwork is confirmed.

Homepage cards show exactly one useful descriptive paragraph per item, with
images, category headings, availability labels and links. Keep detailed features
and connection/storage limits on the app landing pages. Preserve the studio
description and personal introduction; do not reduce summaries to mere titles.

The homepage Wear OS companion section uses a dedicated two-column feature
layout with CSS-framed close-ups of actual Kenai Report Data screens. The
source captures remain unchanged; phone layouts show one readable watch view.

Preserve the studio identity during SEO/layout edits: the original fox-scientist
logo (`assets/tripperdeelabs-logo.png`) belongs in navigation and prominently in
the home hero. Keep “Doing TripperDee things in a TripperDee world.” and the
first-person independent-developer introduction. SEO work is not permission to
remove the owner’s branding, personal copy, or existing useful app information.

## Search, answer discovery, and accessibility

The October 26 pass added stable Organization/WebSite/WebPage identity markup,
visible breadcrumbs with matching structured data, app publisher references, and
linkable FAQ answers. Public content remains static HTML and readable with
JavaScript disabled. Existing robots rules allow search/retrieval crawlers while
retaining the separate training-crawler restrictions. No ranking or AI-citation
guarantee is implied; Search Console verification and account settings remain
unconfirmed.

All 55 public pages have a keyboard skip link. Shared styles provide visible
focus, enlarged navigation targets, reduced-motion support, and wrapping for
large text. Cookie controls are in the document flow, with settings in the
footer, to avoid covering content or keyboard focus. Keep policy prose intact
when changing shared navigation. Run `python3 scripts/check_seo.py` as well as
the catalog check after builds. Browser accessibility checks supplement these
checks; they do not establish full WCAG conformance or screen-reader usability.

## Stick Sprint — October 27, 2026

Coming-soon game page, app-specific privacy policy and support guide: `/stick-sprint/`, `/stick-sprint/privacy/`, `/stick-sprint/support/`. Sources: `seo_content.py`, `seo_pages.py`, `stick_sprint_pages.py`. No Play availability, price, ratings or release date claimed. Development screenshots and provenance are in `assets/apps/stick-sprint/`. Preserve these sources when regenerating the site.

## Math Sprint Castle (October31,2026)

`/math-sprint-castle/` is a development preview, with actual local gameplay/computer-mode screenshots and no public download or purchase offer. Home lists it under In development. The game, support and privacy pages use the shared studio footer. Copy lives in `scripts/seo_content.py` and `scripts/math_sprint_pages.py`; screenshot provenance is in `assets/apps/math-sprint-castle/provenance.json`. Current All Access is preview-only, not working billing.

## Untangle Trails (November 2, 2026)

`/untangle-trails/` presents the current native Android game as coming soon, with six physical-phone development screenshots, the rectangular board and original nautical art. No unverified Play download link or purchase offer is published. `/untangle-trails/privacy/` covers AdMob, UMP choices, Play Billing, local saves and support; `/untangle-trails/support/` explains play and troubleshooting. Sources: `scripts/untangle_pages.py`, `data/untangle-privacy.txt`, and `assets/apps/untangle-trails/`. The catalog generator adds its homepage entry and sitemap routes. No APKs, AABs or credentials are included. Catalog/SEO checks and browser overflow checks at 390px and 1280px passed; mobile page visually reviewed.

Website contact rule (November 2, 2026): every email link and displayed studio support address uses `tripperdeelabs@gmail.com`. Preserve this in generators, policy sources, and published HTML. The catalog checker enforces mailto recipients.

## Neon Air Hockey — November 6, 2026

Product, privacy and support at `/neon-air-hockey/`, `/neon-air-hockey/privacy/` and `/neon-air-hockey/support/`. Maintained source: `scripts/neon_air_hockey_pages.py`. Homepage discovery, sitemap and llms directory included. Uses real 0.3.0 phone screenshots and existing app art; provenance in `assets/apps/neon-air-hockey/`. Coming soon, no download/price claims; Bluetooth explicitly still being tested. Current test-ad practices described. Catalog/SEO checks and six browser route/viewport checks passed.

## Tank Wars — November 6, 2026

Development product/privacy/support at `/tank-wars/`, `/tank-wars/privacy/`, `/tank-wars/support/`. Maintained source: `scripts/tank_wars_pages.py`. Uses generated raster art and actual 0.1.0 emulator captures; source provenance under `assets/apps/tank-wars/`. No public Play link, price or real-radio validation claim. Catalog/SEO checks and all three routes at 390px/1280px passed browser overflow/image checks.

## Survival — November 9, 2026

Product, privacy and support routes are maintained by `scripts/survival_pages.py`. Planned US$0.99 upfront, adults18+, no ads/IAP; coming soon, no store badge or offer schema. Actual native preview screenshots and AI-generated icon/feature art come from Survival 0.9.1 (12), with capture provenance retained. Optional online provider/location processing is disclosed. No app binary, private signing material or owner location is published.

## Retro Arcade privacy policy — November 10, 2026

`/retro-arcade/privacy/` is the public policy for the resource-only Wear OS face `com.tripperdeelabs.retroarcadewatch`. Its maintained source is `retro-arcade/privacy/index.html`; the catalog generator discovers this standalone page for the sitemap and must preserve its contents. No product page, Play availability claim, APK/AAB download, source archive, pricing offer or website analytics was added to this policy page. This publication is separate from Play Store submission.

## Shared privacy workflow — November 10, 2026

Use `/privacy/watch-faces/` for qualifying resource-only Wear OS faces after verifying their data practices match. `/privacy/apps/` is a directory, not a substitute policy URL for Play. Existing app policies and old URLs remain valid. Do not move ads/accounts/cloud/location products to the watch policy. For new apps reuse a policy only after its actual SDKs, permissions, collection/sharing, retention/deletion and audience practices are covered; otherwise update the relevant policy or add a product-specific supplement. Check the developer identity matches the Play listing. Each app still needs its own truthful Console declarations. Keep this directory updated when adding policies.

## November 20, 2026: Watch Faces collection and Origins privacy

`/watch-faces/` is the 19-design collection, linked from the home navigation and sitemap. `data/watch-faces.json` records names, exact Play links, existing Play-icon provenance, current US prices and listing availability. Seventeen public faces are $0.99; Launch Vector is free. Puppy Time is marked coming soon because its supplied package listing returns 404. Do not show a working purchase button until its public listing is confirmed.

Regenerate only this page with `python3 scripts/watch_faces_pages.py`; the full catalog builder also calls it. Shared page rendering now lives in `scripts/page_template.py`, preserving the existing site design and consent-gated analytics. The shared watch privacy page names every collection face while keeping existing product-specific policies and companion-app boundaries intact.

Origins privacy paragraphs match `/home/jt/projects/updated/origins/PRIVACY-DRAFT.txt` exactly; internal unpublished/publication instructions were omitted from the public page. Both privacy updates are dated November 20, 2026. The maintained Origins source is `data/origins-privacy.txt`.

Checks: catalog and SEO validators; exact Origins paragraph comparison; all 19 names and icons; 320/390/1440px browser layouts, image loading and no horizontal overflow. Publication uses the existing GitHub Pages main/root workflow. This website update does not submit Origins or any watch to Google Play.

## Zodiac collection — November 21, 2026

The Watch Faces page now previews all twelve scenic zodiac faces with native emulator screenshots and explicit coming-soon status. These are not live Play offers. Entries and image provenance live in `data/watch-faces.json`; render with `python3 scripts/watch_faces_pages.py`. The shared policy canonical source is `privacy/watch-faces/index.html`; it now names all twelve zodiac packages and preserves the eight previously prepared holiday/other additions. No private APK/AAB, signing material or local source projects are published. Both existing page URLs already appear in the sitemap.

## November 21, 2026: consent UI removed

At the owner’s request, the website loads its existing G-77H5RENPZ3 Analytics tag automatically. The consent banner, Cookie settings button, stored-choice gate and associated CSS were removed. The legacy cookie-consent.js URL remains to serve existing pages. Google signals and advertising personalization remain disabled. Website privacy text now reflects automatic measurement. App policies are unchanged.


## ClapFind — November 22, 2026

Development product, privacy and support pages: `/clap-find/`, `/clap-find/privacy/`, `/clap-find/support/`. Maintained source: `scripts/clap_find_pages.py`; the catalog builder renders these routes. ClapFind is a nearby Android phone finder using clap detection, alarm sound, vibration and optional flashlight. Audio is processed on-device; no audio is saved or uploaded. Planned one-time US price: $0.50. No public Play listing, APK or AAB is published. Device testing, store assets and Play review remain before release.

## Glowglass — November 25, 2026

Product, privacy and support routes: `/glowglass/`, `/glowglass/privacy/`, `/glowglass/support/`. Maintained source: `scripts/glowglass_pages.py`, integrated into the catalog builder. The page describes the 60-puzzle 1.0.2 candidate and planned $0.99 upfront price, clearly marked coming soon. Actual desktop-rendered game captures show the vivid arcade board with chunky jewel art; provenance is in `assets/apps/glowglass/provenance.json`. No store availability, download badge, reviews or physical-device verification is claimed. No binaries or credentials are included.

## Clap Counter privacy canonical consolidation — December 3, 2026

The legacy `/clap-counter/privacy-policy/` address uses an immediate HTML redirect, canonical and fallback link to `/clap-counter/privacy/`. This static GitHub Pages redirect is not an HTTP 301. The policy content at the destination is unchanged. Internal privacy directories use the current policy, and the sitemap generator excludes non-self-canonical aliases. Catalog and SEO checks cover the redirect target, canonical and sitemap exclusion. This corrects the confirmed duplicate-policy configuration; it does not establish which URL Google flagged or guarantee indexing.

## Tabletop Checkers — December 16, 2026

Product/privacy/support routes at `/checkers/`, `/checkers/privacy/`, `/checkers/support/`. Maintained prose is `data/checkers-pages.json`, renderer `scripts/checkers_pages.py`, called by the catalog builder. Real 0.1.0 TEST emulator captures with provenance are in `assets/apps/checkers/`. Coming soon, everyone including children, planned free play and US$0.49 Remove Ads; no store/download offer or release claim. Owner authorized website publication; this does not authorize a Play release or live ad activation.

## Fleet Battles — December 16, 2026

Owner-authorized product/privacy/support publication at `/fleet-battles/`, `/fleet-battles/privacy/` and `/fleet-battles/support/`. Native Android0.1.0 TEST preview, intended package com.tripperdeelabs.fleetbattles; no public Play listing or download badge. Classic/Quick hidden fleets, three solo rivals and Bluetooth. Owner approved everyone including children, planned free/ads and US$0.49 once remove_ads. SDKs included but ads/checkout inactive. Physical radio and live commerce acceptance pending.

Maintained prose: `data/fleet-pages.json`; scoped renderer `scripts/fleet_pages.py` uses `page_template.py` and is integrated into the catalog generator. Real Android emulator captures and provenance in `assets/apps/fleet-battles/`. Run `python3 scripts/fleet_pages.py` for an isolated page/directory update. Original app source `/home/jt/projects/android-fleet-battles`. Do not publish APKs, account credentials or claim Play availability.


## Studio redesign — December 19, 2026

The owner requested a less AI-looking website: more personal writing, actual product imagery and less repetitive presentation. The studio homepage now introduces Jeremey, features actual Moto Thrash gameplay, and offers a compact directory of all 40 existing product routes. Cream, forest green, rust and serif headlines define the presentation; the existing fox identity and product-specific artwork remain.

Maintained sources: `scripts/studio_pages.py`, `data/studio-directory.json`, `studio.css`, `studio.js` and the shared `scripts/page_template.py`. Run `python3 scripts/studio_pages.py` to rebuild only the homepage and update shared headers, footers and gallery accessibility without regenerating product/policy copy. The full catalog builder runs this final presentation pass after its product generators. Add new homepage products to `data/studio-directory.json`; do not rely on a temporary generated homepage insertion. App icons copied from existing signed handoffs are documented in `data/studio-icon-provenance.json`.

Search and categories run entirely in the browser. All 40 links remain in the HTML and are visible without JavaScript; JavaScript initially shows 12 with a Show all button. Existing category fragments resolve to the corresponding filter. Analytics behavior, app prices, store URLs, support destinations, and policy bodies are preserved. Existing homepage development labels for Clap Counter, Bluetooth Drag Racing and Tank Wars were reconciled with the owner's release report or already-published product pages; this is not a new Console availability audit.

Validation: 32 browser layouts across 320/390/768/1440px; category/search/no-results/reset/Show all/legacy-fragment/no-JavaScript checks; 44 landing pages at 320px with no horizontal overflow or axe WCAG A/AA violations; catalog and SEO checkers passed. Main text on 127 existing product/support/policy pages was compared against the publication base and preserved. Actual desktop/mobile renderings were inspected. Automated checks do not replace assistive-technology user testing. App binaries, monetization and Play listings were not changed.

Prepared in the separate `website/studio-refresh-2026-12-19` worktree to preserve unrelated unpublished drafts in the original checkout. Review evidence is retained locally at `/home/jt/projects/tripperdeelabs-website-redesign-review/` and is not deployed.

## Pocket Putt — December 20, 2026

Owner-authorized publication of `/pocket-putt/`, `/pocket-putt/privacy/` and `/pocket-putt/support/`. Maintained copy `data/pocket-putt-pages.json`, scoped renderer `scripts/pocket_putt_pages.py`, integrated into the catalog build. Run that renderer then `scripts/studio_pages.py` to refresh these pages and the homepage directory. Source artwork/provenance in `assets/apps/pocket-putt/`; original AI promotional illustrations are explicitly labeled, not screenshots. No app binaries or credentials published.

Coming soon, 18-hole mini golf with offline Bluetooth, solo and pass-and-play. Everyone including children, planned free with completed-round interstitials and one-time Remove Ads. Actual ads/purchases are still being configured; no Play link or production-release claim. Policy copy matches the bundled0.2.0 app policy and describes local saves, Bluetooth, family ad settings and Play billing. Website authorization does not authorize Play submission or account setup.

## Private Files privacy — December 25, 2026

`/private-files/privacy/` is the dedicated policy for `com.tripperdeelabs.privatefiles`, configured 0.1.1/code2. Its maintained standalone source is `private-files/privacy/index.html`, imported from the app's current `web-copy/privacy.html`. Catalog generation preserves the policy and discovers its canonical route for the sitemap. The policy describes local encrypted files, original/export boundaries, unrecoverable loss, Google Play Billing and SDK processing, and the ten-file free limit. No product-page publication, availability claim, app binary, licensing key, website analytics, or Play Console change is included.

## Bluetooth Reversi privacy — December 25, 2026

`/bluetooth-reversi/privacy/` is the dedicated policy for `com.tripperdeelabs.bluetoothreversi`, setup 0.1.0/code1. Its maintained standalone source is `bluetooth-reversi/privacy/index.html`, imported from the app's `web-copy/privacy.html`. Catalog generation preserves the page and discovers its canonical route for the sitemap. The policy describes local game storage, companion Bluetooth pairing, disabled setup commerce, planned child-directed ads/purchases, SDK processing and support. This publication adds only the policy and its sitemap entry; Reversi product/support pages remain unpublished, and no app binary or Play/AdMob setting is changed.

## GeoScroll privacy — December 26, 2026

`/geoscroll/privacy/` is the dedicated policy for `com.tripperdeelabs.geoscroll`, 0.7.0/code23. Its maintained standalone source is `geoscroll/privacy/index.html`, prepared from the app handoff's policy using the current studio layout. Catalog generation preserves this page and discovers its canonical route for the sitemap. The policy describes local learning records, parent controls, offline text-to-speech, optional external sharing/support, disabled checkout, and retention/deletion. The app privacy directory links to it. This page has no analytics loader. Product/support drafts and app binaries are not published by this change.

Owner workflow correction: required app privacy pages are created or updated, published on this existing site, and verified during new-app builds and Play Store preparation. Preserve explicit task restrictions and unrelated website drafts. This standing instruction does not authorize Play uploads or production releases.

## Five tabletop games — December 26, 2026

Owner-authorized product, privacy and support pages for Bluetooth Dominoes, Bluetooth Mancala, Chinese Checkers: Bluetooth, Bluetooth Backgammon and Bluetooth Ludo. Maintained renderer: `scripts/tabletop_classics_pages.py`, called by the catalog builder. Studio directory, policy directory and sitemap include all five. Every game is marked coming soon; there are no Play download links or app binaries on the website.

Each 0.1.0/code1 setup candidate has solo, same-phone and two-player Bluetooth modes. Ads and checkout remain disabled, with planned free play and US $0.49 once Remove Ads. Privacy pages distinguish current local features from future provider processing and contain no analytics loader. Product/support pages keep the existing website analytics behavior. Original promotional art and actual native Android release screenshots are documented in each `assets/apps/bluetooth-<game>/provenance.json`. Physical Bluetooth and Play-installed commerce acceptance remain pending.

For a scoped rebuild, run `python3 scripts/tabletop_classics_pages.py`. The full studio build refreshes the homepage. Publication verification and exact candidate hashes are retained in the Android handoffs rather than published as downloads.

December 27 update: the five 0.1.1/code2 candidates enable Google Play checkout for internal testing, while ad requests remain disabled. Product, privacy and support copy now distinguish enabled purchase processing from planned advertising and historical0.1.0 setup behavior. No public Play availability is claimed.


## Scopa and Truco Paulista — December 27, 2026

The two coming-soon games each have product, privacy and support routes at `/scopa/` and `/truco-paulista/`. Maintained copy is in `scripts/world_cards_pages.py`, invoked by the main catalog generator. Current native candidate: 0.1.0/code 1, English, two players, ages 13+, free gameplay, planned eligible completed-solo-match ads and US $0.99 once to remove ads. Ads and checkout are disabled; no public Play download is claimed. Physical Bluetooth and Play-installed purchase/ad verification remain pending. The pages contain real signed-release screenshots and original studio art; provenance is alongside each asset set. No binaries, account secrets or unrelated drafts are published.

## Rescue Buddies four-island privacy — December 28, 2026

Required policy for com.tripperdeelabs.rescuebuddies 0.2.0: forty preview missions across four islands, local same-screen/solo play, no ads or analytics, inactive Billing integration, no checkout or Bluetooth. Maintained by scripts/rescue_buddies_privacy.py and the catalog build. Product/support marketing drafts are retained with the Android project, outside this publication. No Play upload or store availability is implied.


## Skybound: Pole Vault privacy — December 31, 2026

Required policy at `/skybound-pole-vault/privacy/` for `com.tripperdeelabs.skyboundvault`. Maintained standalone source: `skybound-pole-vault/privacy/index.html`, prepared from the app’s web-copy policy. Catalog generation preserves the page and discovers its canonical URL. The current0.1.0/code1 setup APK still disables ads, consent requests and checkout; future child-directed ads and optional $0.49 ad removal are explicitly described as planned. AdMob IDs have been returned but do not activate the existing binary. No product/support marketing, app binary, account setting or Play upload is included.
