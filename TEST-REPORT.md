# Test report — Emerald Campus rebuild, 1 January 2027

## Automated suite

`python3 tests/test_site.py` — 363 passed, 0 failed.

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
