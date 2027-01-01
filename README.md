# Fawzia Agro website

Emerald Campus rebuild, 1 January 2027. Emerald, teal, graphite, lime and amber in dark mode. Mint, ivory and teal in light mode. Bold colour blocking with premium rounded cards. Both modes share identical content and module order.

## Purpose

A professional public presence for the planned 20–30 acre integrated farm estate. Copy stays honest about phasing. Self-sufficiency is a maturity target of three to five years. Unknown details read Not stated.

## Routes

Clean directory URLs only: `/`, `/estate/`, `/produce/`, `/livestock/`, `/visit/`, `/about/`, `/contact/`, plus a custom `404.html` that never appears in navigation. Internal links stay relative so the site works under any host path.

## One-place domain switch

Custom domain connection is intentionally skipped for now. Every absolute public URL comes from one value:

- File: `site.config.json`
- Field: `baseUrl`
- Current value: `https://hriduan-workspace.github.io/fawzia-agro`
- Future example: `https://www.fawziaagro.com` with no trailing slash

When ready: change `baseUrl` in that one file, run `python3 tools/build.py`, then redeploy by pushing to the repository main branch. Canonical tags, Open Graph URLs, structured data, sitemap and robots all regenerate together. No page needs hand editing. Static hosting cannot rewrite canonical tags at request time, so the build step is the honest instant switch. Internal links need no change at all.

Domain connection itself also needs the host steps at that time: add the custom domain in GitHub Pages settings, create the DNS records the host shows, wait for the certificate, then enforce HTTPS. A `CNAME` file is added only if the publishing source requires it. None of that is done today.

## Local run and test

```bash
python3 tools/build.py
python3 tests/test_site.py
python3 -m http.server 8923
```

The test suite covers routes, link resolution, contrast in both themes, heading and metadata rules, the comma rule, responsive breakpoints, tap targets and the one-place domain switch in a temporary copy.

## Deployment boundary

Push and GitHub Pages verification were authorised for this rebuild update only on 1 January 2027. The rebuild is pushed to the main branch and the Pages address is verified live at https://hriduan-workspace.github.io/fawzia-agro/ with every route and image returning 200. Later updates need fresh approval. No custom domain, no DNS change and no CNAME file in this update.

## Interlinks

The network footer names DailyBasket as supershop supply partner, Saffron Dine as restaurant supply partner and SwiftHaul as distribution partner. Live sister-site URLs read Not stated until each address is verified live.

## Performance budget

Total site weight stays under 2.6 MB for sixteen retina photographic images with lazy loading below the fold with no web fonts and no external requests. Concept imagery ships as SVG wrappers with embedded JPEG data. See IMAGE-AUDIT.md for the exact image inventory.
