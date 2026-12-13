# MorePerCart website

This repository contains the public marketing site for [morepercart.com](https://morepercart.com). To preview it locally, run `python3 -m http.server 8000` from the repository and open `http://localhost:8000`.

Shared navigation, button and card feedback lives in the **Website interaction states** section of `styles.css`. A fine pointer enables hover highlights and lift. Touch uses pressed-state colors for controls, and open FAQ rows retain their highlight. Keyboard focus uses a visible outline. Reduced-motion preferences keep the colors while suppressing lift.

When updating these styles, check the homepage feature cards, demo controls and FAQ. Check the shared header on the support and legal pages, including at 320px wide.

The homepage declares the existing 180×180 app icon at `/apple-touch-icon.png` as the Google Search favicon. Keep this URL stable and crawlable when updating the artwork.
