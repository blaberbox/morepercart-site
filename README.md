# MorePerCart website

This repository contains the public marketing site for [morepercart.com](https://morepercart.com). To preview it locally, run `python3 -m http.server 8000` from the repository and open `http://localhost:8000`.

Shared navigation, button and card feedback lives in the **Website interaction states** section of `styles.css`. A fine pointer enables hover highlights and lift. Touch uses pressed-state colors for controls, and open FAQ rows retain their highlight. Keyboard focus uses a visible outline. Reduced-motion preferences keep the colors while suppressing lift.

When updating these styles, check the homepage feature cards, demo controls and FAQ. Check the shared header on the support and legal pages, including at 320px wide.

The homepage declares the existing 180×180 app icon at `/apple-touch-icon.png` as the Google Search favicon. Keep this URL stable and crawlable when updating the artwork.

## Homepage capabilities

The homepage leads with six capability panels covering the shopping journey and merchant workflow. Product and rewards panels use existing demo-store screenshots. The discount, after-payment, campaign and analytics previews use illustrative values. At narrow widths the panels stack. The section links work without JavaScript.

Before updating public feature claims, read the private app repo’s `docs/SALES-AND-MARKETING.md`, `docs/app-store-listing.md`, `FEATURES.md`, `HANDOFF.md` and `docs/WORKLOG.md`. Keep Shopify approval and data-access conditions alongside the relevant claims. When handing off site work, update this README and the applicable project work log with what changed, verification and remaining work.

The December 19 refresh covers tiered bundle building, product block layouts, cart sharing, pairing rules, phone preview, a fallback after-payment offer, placement reporting and finished A/B tests. The help center now includes an Analytics guide. The 32 KB figure is the combined gzip size of the core and cart drawer scripts in the December 19 app checkout. The App Store launch still depends on the app’s release checklist.

Run `python3 tools/build_pages.py` after editing a generated help page or the shared support header or footer. Keep new public pages in `sitemap.xml` and check their links from the homepage or help center.

## Waitlist, demo, and support copy

The homepage delegates signup and confirmation to the hosted Google Form. The cart demo restores keyboard focus when a control is replaced. Keep the website reply promise aligned with merchant admin Help and use an email request for setup calls. The privacy policy is the source for data-sharing details.

## Shared brand system

Use the [Colton Labs master guidelines](https://github.com/blaberbox/colton-labs-website/tree/main/docs/brand). Keep [brand.css](brand.css) aligned with the studio palette. MorePerCart uses orange for its product accent.

## Website work log

Rewrote feature, help and support copy around example orders. Keep the $285 bag and $145 sunglasses consistent with the cart demo. Edit help and comparison examples in tools/build_pages.py and regenerate them from support.html. Each page links to all three brands before the footer. Keep the local GIF and SVG pairs together for motion preferences and the pause control.

Local checks covered all 15 pages at 320, 390, 768 and 1440 pixels, internal links, structured data, animated logos and reduced motion. Recheck deployment on morepercart.com after a Pages build. Shopify launch status and app permissions remain separate.
