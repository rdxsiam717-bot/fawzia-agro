# Test report — Emerald Campus rebuild, 1 January 2027

## Automated suite

`python3 tests/test_site.py` — 1009 passed, 0 failed at 1.5.0.

Coverage: seven routes present, unique titles and descriptions, canonical and Open Graph and structured data per route, no file-name links, every internal link resolves, skip link, theme toggle, network footer, comma rule, religious-event ban, decorative SVG labelling, sitemap and robots, no CNAME file, dark and light tokens, breakpoints at 560, 820, 1020 and 1800 pixels, reduced motion, visible focus, tap targets of at least 44 pixels, theme persistence code, home design markers, honest maturity wording, ownership wording, Community Complex separation.

## Contrast measured

- Dark text on background: 18.09 to 1
- Dark muted on card: 9.13 to 1
- Dark lime button ink: 10.58 to 1
- Light text on background: 13.70 to 1
- Light muted on card: 7.61 to 1
- Light accent button ink: 5.42 to 1
- Light amber on card: 5.47 to 1
- Dark amber on card: 7.74 to 1

Every measured pair passes the 4.5 to 1 threshold.

## Local serving

Local server returned 200 for all seven routes plus sitemap, robots, stylesheet and script. Home title read back as Home | Fawzia Agro.

## One-place domain switch

Temporary copy test changed only `baseUrl` in `site.config.json` to an example custom domain, ran `tools/build.py`, then verified zero stale old-host strings, 32 regenerated absolute URLs and unchanged internal links. The switch test now runs inside the main suite.

## Honest gaps

No headless browser is available in this environment, so rendered screenshots at mobile, tablet, laptop, PC and TV widths are not yet captured. Responsive behaviour is verified by breakpoint rules, fluid grids and DOM checks. Theme persistence and keyboard path are code verified rather than clicked in a real browser.

## Precision pass 1.1.0

Concept comparison recorded in CONCEPT-COMPARISON.md. Local server returned 200 for all seven routes plus sitemap, robots, CSS, JavaScript and hero image. No headless browser exists in this environment, so rendered screenshots at phone, tablet, laptop and TV widths remain unverified by pixels. Layout proof rests on fluid grids, breakpoints and DOM checks until a browser pass runs.

## Image identity pass 1.2.0

IMAGE-AUDIT.md records every concept slot and every shipped image. The generated hero replaces a crop with duplicate chip icons. The solar circle now matches concept order. Every image has dimensions, alt handling, aspect ratio and a loading rule. Live verification table is reported with the pass and checked by curl for every route and image asset.

## Inner hero grid fix 1.2.1

Browser verification at 1920 by 959 showed the 1.2.0 absolute photo rule not producing side by side inner heroes live. Curl comparison proved live CSS and live estate HTML identical to local files, with the 1.2.0 rule present, so the fault sat in the layout approach itself rather than deployment lag. Version 1.2.1 replaces it with explicit grid markup on all six inner routes: pagehero-copy first, pagehero-media second, columns minmax(0,1.12fr) and minmax(0,.88fr), media image filling its column with object-fit cover, single column stacking under 820 pixels. Asset links carry ?v=121 everywhere. Suite result 391 passed with 0 failed. Local server returned 200 for all seven routes, 404 page, sitemap, robots, versioned CSS and JavaScript plus hero images. Pixel proof stays with the parent browser pass.

## Full section audit 1.2.2

SECTION-AUDIT.md records header, hero, stat band, produce cards, bazar banner, sustainability and visit panels, inner sections, footer, search dialog and theme toggle at 390, 768, 1280, 1920 and 2560 pixel widths. Fixes cover laptop header crowding, mobile header folding, fractional grid overflow, banner photo stretch, dialog bounds and table scroll containment. Suite result 414 passed with 0 failed, including overflow and positioning assertions. Pixel proof stays with the parent browser pass on home, estate and produce at wide and narrow widths.

## Polish fix 1.2.3

Browser verification at 1920 by 959 passed for estate and produce inner heroes side by side in light and dark modes. Home header, hero, stat band, produce cards, bazar banner and footer rendered with no cut-off or overlap. Two minor notes were fixed in 1.2.3. The Soil first panel gained a four step soil and feed loop plus flex panel balancing. The produce vegetable image was regenerated at 1024 by 512 from the approved concept subject and shipped at 880 by 440, replacing the soft 370 by 174 crop. Suite result 425 passed with 0 failed. Site weight measured 475,031 bytes, under the 500 KB budget. Local serving returned 200 for all seven routes, sitemap, robots, versioned CSS and JavaScript and every image asset. Narrow 390 pixel rendering could not be pixel tested because the browser had no viewport resize control. That gap is stated plainly rather than claimed as passed.

## Polish fix 1.2.4

Browser verification of live 1.2.3 at 1920 pixels passed the Soil first panel. Five minor notes were fixed locally. Inner heroes gained highlight chips with a shorter 380 pixel band. Visit gate, pulses and bazar images were regenerated as exact subjects. Banner positioning anchors left so the whole truck stays visible. Produce vegetables were sharpened. Suite result 442 passed with 0 failed. Local serving returned 200 for all seven routes, sitemap, robots, versioned CSS and JavaScript, favicon and every image. This pass is prepared locally for approval with no push. Pixel proof of 1.2.4 stays with a browser pass after approval and deployment.

## 1.2.5

467 passed with 0 failed. Contrast 5.42 to 18.09. Renamed host canonical checks plus xlink slice checks plus footer safe-area checks included.

## 1.2.6

534 passed with 0 failed. New checks assert no abstract card art or 400 by 200 placeholders on any page, only logo inline SVG per page, produce page photographic files matching home, estate plus livestock plus visit photographic cards, livestock image dimensions with xlink slice, soil gap tightening plus audit-126 versioning. Contrast 5.42 to 18.09. Weight under the honest 850 KB photographic budget.

## 1.2.7

582 passed with 0 failed. New checks assert audit-127 versioning on every page, flex equal-height cards, bottom-pinned tag pills, stretched grids, tighter soil tiles, exact estate plus visit subject files with retina 960 by 480 xlink slice wrappers, descriptive alt subjects plus reduced image reuse counts. Contrast 5.42 to 18.09. Sixteen photographic images. Weight under the honest 2.6 MB retina budget with lazy loading below the fold.

## 1.2.8 footer gap fix

609 passed with 0 failed. New checks assert audit-128 versioning on every page, footer margin plus padding ceilings, column plus row gap ceilings, reset heading paragraph plus list margins, legal row closeness, section to footer gap cap, tablet two column tightening plus mobile single column tightening. Before values desktop: section to footer about 105 pixels, top padding about 44 pixels, legal divider to text about 54 pixels, bottom padding about 41 pixels. After values desktop: section to footer 64 pixels maximum combined, top padding 36 pixels maximum, legal divider to text 34 pixels, bottom padding 18 pixels plus safe area. Before values mobile 390 pixels: section to footer 74 pixels, top padding 35 pixels, column gap 20.8 pixels, legal divider to text about 51 pixels, bottom padding 38 pixels plus safe area. After values mobile: section to footer 40 pixels combined, top padding 24 pixels, column gap 16 pixels, legal divider to text 28 pixels, bottom padding 16 pixels plus safe area. Phone pixel proof remains Hriduan retest because this browser cannot resize to phone width.

## Footer balance 1.2.9

Explore column narrowed to 0.48fr with brand at 1.5fr, supply at 1.32fr plus honest status at 1.15fr. Honest status carries three true lines so column bottoms align. Tablet fractions 1.15fr plus 0.85fr. Mobile Explore links sit in two tight columns. Assertions cover fractions, balance classes, honest content plus ?v=129 assets on every page.

## Footer content balance 1.3.0

727 passed with 0 failed. Browser residual on 1.2.9: column bottoms at about 20, 50, 105 plus 185 pixels above the divider from honest to brand. Brand plus supply gained true lines. Honest status compressed. Explore kept. Fractions 1.42, 0.44, 1.28 plus 1.18. Assertions cover brand estate lines, supply shelves plus menus plus bazar, compressed honest wording, live links Not stated plus ?v=130 assets on every page. Target bottoms within about 25 pixels at 1920 pixels pending browser pixel proof.

## Footer Explore level 1.3.2

738 passed with 0 failed. Browser residual on 1.3.1: brand, supply plus honest about 60 pixels above the divider, Explore about 25 pixels above the divider and about 35 pixels below the other bottoms. Bazar removed from footer Explore only, Orchards kept, seven links at tight spacing targeting bottoms within about 15 pixels and divider gaps near 25 to 35 pixels. Assertions cover seven-link exact counts, removed Bazar footer link, mobile last-row span plus ?v=132 assets on every page. Browser pixel proof pending parent check after live verification.

## Network alignment polish 1.4.1 — 2 January 2027

- Browser check at 1920 pixels on live 1.4.0 passed footer level with all column bottoms about 20 pixels above the divider. Solar plus orchard link-less cards had larger copy-to-pill gaps. The interconnected bottom row was text only with uneven empty space and links not bottom aligned.
- Bottom row is now photographic cards for BijliBondhu Smart Farm, Community Complex plus Omor Consortium, using exact estate imagery already shipped. Card links and notes sit in a bottom-aligned row with pills aligned below them on every card. Solar cards carry a BijliBondhu flow note with live link Not stated. Orchard field and forage cards carry DailyBasket plus Saffron Dine flow links.
- Farzana Foundation live address verified at 200 before linking. It is now linked in the network section and footer honest status on every page as the connected charity under the Omor Consortium umbrella. BijliBondhu slug checked at 404, so it stays named with live link Not stated. Old foundation names remain zero.
- Completeness recomputed with the same rubric. Home 94 percent, Estate 95 percent, Produce 86 percent, Livestock 83 percent, Visit 87 percent, About 87 percent plus Contact 81 percent.
- Asset links versioned with ?v=141 plus audit-141 marker. Suite grew to 959 checks. Comma rule clean. Dark plus light parity holds. Footer level retained.

## Interconnected network 1.4.0

891 passed with 0 failed. Outbound href allowlist contains only Fawzia Agro canonical routes plus verified DailyBasket, Saffron Dine, SwiftHaul, Community Complex and Omor Consortium addresses, each curl verified 200 before linking. BijliBondhu and Farzana Foundation carry live link Not stated. Old foundation name count zero in shipped files. Four new 960 by 480 images from 1920 by 960 native generation. Footer seven-link Explore retained. Browser pixel proof pending parent check.

## SwiftHaul logo 1.4.2

Suite result recorded in the changelog entry. Checks cover both logo variants on every page, theme toggle rules, precise 44 pixel and 18 pixel placements and zero old-mark filenames.

## Network heading alignment 1.4.3

1073 passed with 0 failed. Browser residual on 1.4.2: SwiftHaul heading pushed lower than DailyBasket plus Saffron Dine headings by the 44 pixel lockup above it. Logo now inline at 34 by 34 pixels inside the heading on every network card plus the Visit delivery card. All card headings share a 34 pixel minimum height flex row so headings share one baseline. Checks cover inline heading logo per page, zero standalone lockups, footer 18 pixel logo unchanged, theme variants plus ?v=143 assets. Contrast 5.42 to 18.09. Comma rule clean.
