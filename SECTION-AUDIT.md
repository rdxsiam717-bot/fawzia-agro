# Section audit 1.2.2 — every section, every width

Widths checked by CSS rule analysis: mobile 390, tablet 768, laptop 1280, PC 1920, TV 2560.
Pixel proof rests with the parent browser pass. This audit fixes every rule-level risk found.

## Header and navigation
- Risk at 821 to 1350 pixels: logo, eight nav links, search, Sign in, Enquire now and theme toggle exceeded the wrap and folded into a messy second row.
- Fix: compact gaps and type under 1240 pixels, Sign in hidden under 1180 pixels, clean hamburger mode under 1020 pixels with the menu opening as a full width column.
- Risk at 390 pixels: logo, menu, search, Enquire now and toggle could not share one row.
- Fix: smaller logo and 44 pixel icon buttons under 560 pixels, Enquire now becomes a deliberate full width second row.

## Home hero
- Risk: fractional grid columns without minimums let long eyebrow or headline text force overflow.
- Fix: minmax(0, ...) columns, min-width 0 on copy and art, eyebrow and buttons wrap within bounds, chips capped to the art width.
- Tablet and mobile stack to one column with chips inside the photo area. TV gains a taller hero.

## Stat band
- Risk: six fractional columns squeezed numbers and text at laptop width.
- Fix: minmax columns, stat min-width 0, number size clamped. Two columns at tablet, one at mobile.

## Produce cards
- Risk: fractional columns plus fixed art height could clip imagery.
- Fix: minmax columns, card min-width 0, art keeps aspect ratio with height auto. Two columns at tablet, one at mobile.

## Bazar banner
- Risk: photo height 100 percent inside an auto mobile row could stretch or leave empty space.
- Fix: minmax columns on desktop, single column under 820 pixels with photo height auto and capped at 300 pixels.

## Sustainability and visit panels
- Risk: two column grid without minimums at tablet widths.
- Fix: minmax columns, panel min-width 0, single column under 820 pixels, panel photo aspect contained.

## Inner page heroes and sections
- Grid rebuild from 1.2.1 retained: copy left, media right, stacked under 820 pixels.
- Tables scroll inside their wrapper only, with a 560 pixel table minimum, so the page itself never scrolls sideways.
- Headings, paragraphs, list items and table cells wrap long words instead of clipping.

## Footer
- Risk: fractional columns squeezed link lists at tablet width.
- Fix: minmax columns, two columns at tablet, one at mobile, legal row wraps.

## Search dialog and theme toggle
- Dialog width capped at 92vw with max height 86vh and internal scroll. Toggle stays a 44 to 48 pixel tap target at every width.

## Global guards
- Horizontal scroll clipped at the root. Images and SVG capped at container width.
- Buttons wrap text and centre within bounds. Route dots flex from a 40 pixel basis.
- TV at 2200 pixels and wider: content max grows to 1760 pixels with 20 pixel body type, so side empty space stays proportionate.

## 1.2.5 footer and card audit

Footer safe-area padding, wrapping legal row and phone legal stack added. Card art cover fitting with emerald ground removes letterbox flat bands at every width in both themes.

## 1.2.6 card audit

Every card on every route checked. Produce, estate, livestock plus visit cards are photographic edge-to-edge with cover fitting in both themes. Soil loop stretches inside its panel so the bottom line follows without an empty gap.

## 1.2.7 pill plus soil audit

Cards on every page use flex column layout with full height inside stretched grids. Card bodies flex to fill, tag pills carry margin-top auto with start alignment, so pills share one bottom line per row regardless of copy length. Soil loop tiles use tighter padding, gap plus line height while keeping the stretched panel balance from 1.2.6.

## 1.2.8 footer gap audit

Footer audited at 1920, 1280, 1024, 768, 430, 390 plus 360 pixel widths by CSS rule measurement. Excess came from stacked section padding, footer margin, footer padding, default paragraph margins, legal margin plus legal padding. All values capped in audit-128 rules. Columns rebalanced so supply network text wraps less. Legal row moved close to its divider. Safe area bottom kept modest. No fixed footer height exists so cut-off cannot return through height clipping.

## Footer balance 1.2.9

- Browser residual on 1.2.8: Explore void near 190 pixels, honest status ending near 100 pixels above the divider.
- Fix: Explore 0.48fr, brand 1.5fr, supply 1.32fr, honest 1.15fr at desktop. Honest status content distributed across three true lines. Tablet 1.15fr plus 0.85fr. Mobile single column with Explore links in two columns at 15 pixel row gap. Tight spacing from 1.2.8 retained with no cut-off risk.

## Footer content balance 1.3.0

- Desktop content distribution fixed honestly. Brand carries integrated estate detail. Supply carries shelves, menus, right-gate distribution plus bazar lines. Honest status compressed. Explore unchanged. Fractions brand 1.42fr, Explore 0.44fr, supply 1.28fr, honest 1.18fr.
- Tablet two balanced columns retained. Mobile single tight stack retained with Explore in two columns. Footer legal row plus safe area unchanged with no cut-off risk.

## Network alignment polish 1.4.1 — 2 January 2027

- Browser check at 1920 pixels on live 1.4.0 passed footer level with all column bottoms about 20 pixels above the divider. Solar plus orchard link-less cards had larger copy-to-pill gaps. The interconnected bottom row was text only with uneven empty space and links not bottom aligned.
- Bottom row is now photographic cards for BijliBondhu Smart Farm, Community Complex plus Omor Consortium, using exact estate imagery already shipped. Card links and notes sit in a bottom-aligned row with pills aligned below them on every card. Solar cards carry a BijliBondhu flow note with live link Not stated. Orchard field and forage cards carry DailyBasket plus Saffron Dine flow links.
- Farzana Foundation live address verified at 200 before linking. It is now linked in the network section and footer honest status on every page as the connected charity under the Omor Consortium umbrella. BijliBondhu slug checked at 404, so it stays named with live link Not stated. Old foundation names remain zero.
- Completeness recomputed with the same rubric. Home 94 percent, Estate 95 percent, Produce 86 percent, Livestock 83 percent, Visit 87 percent, About 87 percent plus Contact 81 percent.
- Asset links versioned with ?v=141 plus audit-141 marker. Suite grew to 959 checks. Comma rule clean. Dark plus light parity holds. Footer level retained.

## 1.4.0 interconnected sections

Every header page carries richer sections plus an Interconnected only network section. Orchards, Bazar and Delivery anchors now land on full sections. Solar depth sits on About. Footer Explore stays seven links level with other columns. No clipping rules changed. Mobile stacks network cards in one column.

## SwiftHaul logo 1.4.2

Logo lockup sits above every SwiftHaul card heading at 44 by 44 pixels and inline in the footer supply line at 18 by 18 pixels. Dark theme shows the dark variant. Light theme shows the light variant. Footer column bottoms stay level.

## Network heading alignment 1.4.3

SwiftHaul logo moved from a 44 pixel lockup above the heading to a 34 pixel inline mark left of the heading text inside the heading. Every card heading uses one flex row with 34 pixel minimum height plus centred alignment, so DailyBasket, Saffron Dine plus SwiftHaul headings share one baseline at desktop width. Mobile stacks cards in one column with the same inline heading. Footer logo plus footer level unchanged.

## Natural truck livery correction 1.5.0

SwiftHaul headings return to plain text on every page. Footer supply line returns to a plain SwiftHaul link with no website logo in the footer. Card headings keep the shared flex baseline row. Network links plus pills keep bottom alignment. Mobile stacks network cards in one column with plain headings plus tight footer rows.
