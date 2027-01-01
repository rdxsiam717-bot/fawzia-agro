# Fawzia Agro image audit — Emerald Campus, 1 January 2027

Approved concept: one 2048 by 1152 board showing dark mode left and light mode right with identical layout. Every photographic slot below was checked against that board for subject, composition, palette, position and proportions.

## Concept image inventory

| Concept slot | Subject and composition | Palette | Position and proportion |
|---|---|---|---|
| Hero photograph | Aerial estate with patchwork fields above, reflective pond centre, orchard rows lower left, solar array and barn lower right | Emerald, lime, teal and amber sunset | Right half of hero card, near square |
| Five overlapping circles | Paddy, pond estate, vegetables, solar panel, mango in that order | Green with amber fruit accent | Under hero checks, equal circles |
| Produce card 1 | Dense green paddy field | Lime green | First card, wide rectangle |
| Produce card 2 | Mixed fresh vegetables with tomato and brinjal | Green, red and purple | Second card, wide rectangle |
| Produce card 3 | Two ripe mangoes among leaves | Amber, rose and green | Third card, wide rectangle |
| Produce card 4 | Yellow mustard flowers beside solar panel and greens | Yellow, navy and green | Fourth card, wide split rectangle |
| Bazar banner | White SwiftHaul truck beside crop rows at sunset | Emerald, lime and amber | Right side of wide banner |
| Visit panel | Estate gate opening to pond and trees with signboard | Deep green and warm path | Right or lower part of visit panel |
| Brand mark | Two-leaf sprout beside Fawzia Agro wordmark | Emerald and lime | Header and footer, square mark |
| Inner page bands | Concept has homepage only, so inner heroes reuse the same approved imagery family | Emerald Campus palette | Right side of each page hero |

## Site image audit and fixes in pass 1.2.0

| File | Source | Used at | Intrinsic size | Finding and fix |
|---|---|---|---|---|
| assets/img/hero-estate.svg | Generated from the approved concept as reference | Home hero, estate hero, livestock hero, social cards, second circle | 680 by 680 | Earlier concept crop carried duplicate glass-chip icons at its right edge. Replaced with a clean generated exact-subject image with no text or UI. Fetch priority high on home hero. |
| assets/img/produce-paddy.svg | Extracted from approved concept | First circle and produce card 1 | 370 by 174 | Exact subject and position. Dimensions and lazy loading added where below fold. |
| assets/img/produce-vegetables.svg | Generated from approved concept crop as reference in 1.2.3 | Third circle, produce card 2 and produce hero | 880 by 440 | Browser check found the 370 by 174 concept crop soft when upscaled in the produce hero. The concept card itself is only about 190 pixels wide on the board, so a sharper extraction was impossible. Generated replacement keeps gourds left, tomatoes centre, brinjals right and leafy greens throughout, with no text. |
| assets/img/produce-fruits.svg | Extracted from approved concept | Fifth circle and produce card 3, about hero | 370 by 174 | Exact subject and position. Dimensions added. |
| assets/img/produce-pulses.svg | Extracted from approved concept | Produce card 4 | 380 by 174 | Exact split composition kept. Dimensions added. |
| assets/img/thumb-solar.svg | Extracted solar half of concept card 4 | Fourth circle | 370 by 348 | Gap closed. The fourth circle previously reused pulses, while the concept shows solar. |
| assets/img/bazar-delivery.svg | Extracted from approved concept | Bazar banner and contact hero | 586 by 208 | Exact truck, crop rows and sunset. Dimensions and lazy loading kept. |
| assets/img/visit-gate.svg | Extracted from approved concept | Visit panel and visit hero | 406 by 194 | Exact gate, pond and signboard. Dimensions and lazy loading kept. |
| assets/favicon.svg plus inline logo | Drawn leaf mark in brand palette | Browser icon, header and footer | 48 by 48 viewBox | Consistent premium identity in both themes. Soft emerald shadow added. |

## Brand identity rules applied

- Dark mode stays emerald, teal and graphite with lime and amber accents.
- Light mode stays mint, ivory and teal with identical content and module order.
- Rounded premium cards, pill buttons, leaf logo and the same image positions hold across every page.
- Every content image carries descriptive alt text. Decorative circles sit inside an aria-hidden group with empty alt text.
- Every image carries width and height plus CSS aspect ratio, so layout does not shift while loading.
- Below-fold images load lazily. The home hero loads with high fetch priority.
- Social cards now use the hero image through og:image and twitter:image, regenerated from the one central baseUrl value.
- Images ship as SVG wrappers with embedded JPEG data because the repository connector accepts UTF-8 text. Browsers render them as normal images.

## Polish fix 1.2.3 image notes

Remaining concept imagery was recompressed at quality 65 with no visible loss intended, funding the larger vegetable image inside the 500 KB budget. Final site weight measured 475,031 bytes across the rebuild folder. Every image was then checked live by HTTP status, content type and byte size after push.

## Polish fix 1.2.4 image notes

Visit gate regenerated at 700 by 350 with stone pillars, pond, trees and a blank wooden signboard. Pulses regenerated as one seamless mustard and pulse field at 560 by 280 with no split seam. Bazar delivery regenerated at 700 by 350 with the whole SwiftHaul truck inside the frame. Banner CSS anchors the photo left so cover cropping cannot cut the truck. Produce vegetables sharpened at 660 by 330. Hero estate recompressed at 510 by 510. Total weight stays under the 500 KB budget. Prepared locally for approval with no push in this pass.

## 1.2.5 phone-safe exact imagery

Four produce images regenerated exact at 1200 by 608 and shipped 720 by 360 baseline JPEG with slice fill plus xlink support. Every other image re-encoded the same phone-safe way. Final card subjects viewed and verified individually before shipping.

## 1.2.6 photographic cards on every page

Thirteen inline abstract card illustrations removed from produce, estate, livestock plus visit. Produce cards match home photographic files exactly. Three generated livestock photographs ship at 720 by 360 baseline JPEG inside slice-filled SVG wrappers with xlink support. Estate plus visit reuse hero estate, visit gate, orchard fruit plus bazar delivery imagery. Only the leaf logo remains inline SVG on any page.

High-resolution amendment: all eleven images regenerated exact-subject at 2048–3008px native and shipped retina-sized (cards 960×480, hero 1280×1280, bazar 1200×600, gate 1100×550, solar 480×480) at JPEG quality 62 baseline inside slice SVG wrappers. No Bangladesh map is used anywhere on the site.

## 1.2.7 exact card subjects

Five generated photographs at 1920 by 960 native, visually checked one by one, shipped 960 by 480 baseline JPEG quality 70 inside slice SVG wrappers with xlink support, descriptive alt text, dimensions plus lazy loading. estate-ponds shows six ponds three each side of the entrance road with papaya banks, duck sheds plus fishing decks. estate-triplex shows the three-storey house with ground floor office entrance, gardens plus dwarf fruit trees. visit-pond-deck shows the fishing deck, shaded sitting setup, rods plus ducks. visit-kureghor shows the thatched bamboo hut with meeting table plus cushions. visit-bazar shows striped canopy stalls laden with mangoes, papayas, eggs, rice sacks plus vegetables with no identifiable faces. Sixteen photographic images ship in total. No Bangladesh map is used.

## Network alignment polish 1.4.1 — 2 January 2027

- Browser check at 1920 pixels on live 1.4.0 passed footer level with all column bottoms about 20 pixels above the divider. Solar plus orchard link-less cards had larger copy-to-pill gaps. The interconnected bottom row was text only with uneven empty space and links not bottom aligned.
- Bottom row is now photographic cards for BijliBondhu Smart Farm, Community Complex plus Omor Consortium, using exact estate imagery already shipped. Card links and notes sit in a bottom-aligned row with pills aligned below them on every card. Solar cards carry a BijliBondhu flow note with live link Not stated. Orchard field and forage cards carry DailyBasket plus Saffron Dine flow links.
- Farzana Foundation live address verified at 200 before linking. It is now linked in the network section and footer honest status on every page as the connected charity under the Omor Consortium umbrella. BijliBondhu slug checked at 404, so it stays named with live link Not stated. Old foundation names remain zero.
- Completeness recomputed with the same rubric. Home 94 percent, Estate 95 percent, Produce 86 percent, Livestock 83 percent, Visit 87 percent, About 87 percent plus Contact 81 percent.
- Asset links versioned with ?v=141 plus audit-141 marker. Suite grew to 959 checks. Comma rule clean. Dark plus light parity holds. Footer level retained.

## 1.4.0 new images

Dairy shed, fish harvest, solar greenhouse and packing shed generated exact subject at 1920 by 960 native, viewed before shipping, encoded baseline JPEG quality 70 inside 960 by 480 slice SVG wrappers with xlink support, alt text, dimensions and lazy loading.

## SwiftHaul logo 1.4.2

Latest approved SwiftHaul logo from its live site ships in dark and light variants. The delivery truck photograph now carries the approved logo and wordmark, with the old green mark removed.

## Natural truck livery correction 1.5.0

Delivery truck regenerated at 1920 by 960 native and served at 1920 by 960 inside bazar-delivery.svg. Latest SwiftHaul logo plus wordmark sit as painted vehicle livery on the cargo panel with natural perspective plus sunset shading. No flat white box remains. Standalone SwiftHaul logo assets are deleted with zero forced logo references in shipped HTML plus CSS.
