# MorePerCart website

This repository contains the public marketing site for [morepercart.com](https://morepercart.com). To preview it locally, run `python3 -m http.server 8000` from the repository and open `http://localhost:8000`.

Shared navigation, button and card feedback lives in the **Website interaction states** section of `styles.css`. A fine pointer enables hover highlights and lift. Touch uses pressed-state colors for controls, and open FAQ rows retain their highlight. Keyboard focus uses a visible outline. Reduced-motion preferences keep the colors while suppressing lift.

When updating these styles, check the homepage feature cards, demo controls and FAQ. Check the shared header on the support and legal pages, including at 320px wide.

The homepage declares the existing 180×180 app icon at `/apple-touch-icon.png` as the Google Search favicon. Keep this URL stable and crawlable when updating the artwork.

## Homepage capabilities

The homepage leads with six capability panels covering the shopping journey and merchant workflow. Product and rewards panels use existing demo-store screenshots. The discount, after-payment, campaign and analytics previews use illustrative values. At narrow widths the panels stack. The section links work without JavaScript.

Before updating public feature claims, read the private app repo’s `docs/SALES-AND-MARKETING.md`, `docs/app-store-listing.md`, `FEATURES.md`, `HANDOFF.md` and `docs/WORKLOG.md`. Keep Shopify approval and data-access conditions alongside the relevant claims. When handing off site work, update this README and the applicable project work log with what changed, verification and remaining work.

## Waitlist, demo, and support copy

The homepage delegates signup and confirmation to the hosted Google Form. The cart demo restores keyboard focus when a control is replaced. Keep the website reply promise aligned with merchant admin Help and use an email request for setup calls. The privacy policy is the source for data-sharing details.
