"""Builds the help articles and the comparison guide from support.html's header and footer.
Run from the repo root: python3 tools/build_pages.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
base = (ROOT / "support.html").read_text()
HEAD = base[: base.index("<title>")]
CHROME_TOP = base[base.index("</head>") : base.index('<main class="band">')]
FOOT = base[base.index("</main>") :]

PAGES = {}


def page(slug, title, desc, body):
    PAGES[slug] = (title, desc, body)


page("help.html", "Help center", "Step-by-step help for MorePerCart, the Shopify cart drawer and upsell app: setup, offers, free gifts, importing pairings, languages and troubleshooting.", """
<h1>Help center</h1>
<p>Short, practical guides for setting up and running MorePerCart. Can't find an answer? Email <a href="mailto:help@morepercart.com">help@morepercart.com</a> and a real person in Arizona replies within 1 business day, usually much sooner.</p>
<ol class="list">
<li><a href="help-getting-started.html">Getting started in 5 minutes</a></li>
<li><a href="help-offers.html">Offer types and when to use each</a></li>
<li><a href="help-analytics.html">Read your offer reports</a></li>
<li><a href="help-free-gifts-and-codes.html">Free gifts and discount codes</a></li>
<li><a href="help-import-pairings.html">Moving from another cart app: import your pairings</a></li>
<li><a href="help-languages.html">Languages and currencies</a></li>
<li><a href="help-drawer-not-showing.html">The cart drawer isn't showing</a></li>
</ol>
<p>Choosing an app? Read <a href="compare.html">what to compare in a cart upsell app</a>.</p>
""")

page("help-getting-started.html", "Getting started in 5 minutes", "How to install MorePerCart, switch on the cart drawer, add the product page block and check preview visibility and understand which discounts pause.", """
<h1>Getting started in 5 minutes</h1>
<ol class="list">
<li><b>Install MorePerCart</b> from the Shopify App Store. You land on the app's Home page in your Shopify admin.</li>
<li><b>Choose who sees the drawer.</b> In Cart drawer → Show to, choose <b>Theme editor and preview link</b> and save before enabling the embed. Anyone who opens the link can see the drawer in that tab.</li>
<li><b>Switch on the cart drawer.</b> On Home, use <b>Open theme editor</b> in the setup checklist. The theme editor opens with the MorePerCart cart drawer selected under App embeds. Click <b>Save</b>.</li>
<li><b>Optional: suggestions on product pages.</b> On Home, use <b>Add product page block</b> and add “You may also like” to your product template. Choose a grid, list or carousel and set columns for computers and phones. You can show suggestions on the page or in a popup after Add to cart. Save the theme.</li>
<li><b>Set your free-shipping amount</b> in Settings so the progress bar matches your real shipping rates.</li>

</ol>
<h2>Before testing checkout</h2>
<p>Preview is a visibility setting. <strong>Orders are real.</strong> After sync, preview stops new gifts and pauses bundle builders, other discounts, checkout offers and after-payment offers. An existing gift rule can still discount eligible gift lines. Check totals and stop before submitting an order.</p>
<p>When ready for shoppers, select <b>Everyone (live)</b> and save. If you offer gifts, <a href="help-free-gifts-and-codes.html">enable the gift price check</a> before activating them.</p>
<h2>Next steps</h2>
<p>Create your first offer on the Offers page, or use one of the ready-made offers built from your own orders. See <a href="help-offers.html">offer types</a>.</p>
<p>Use the Computer and Phone views in the cart drawer preview to check how your settings fit before going live.</p>
<p>Prefer a hand? Email us to request a free setup call and we’ll reply to arrange a time.</p>
""")

page("help-offers.html", "Offer types and when to use each", "The offer types in MorePerCart: pairings, bundles, quantity breaks, free gifts, add-ons, spend more save more, upgrades, thank-you and after-payment offers.", """
<h1>Offer types and when to use each</h1>
<p>Create offers on the Offers page with <b>Create offer</b>. Without any offers, the cart drawer still suggests products using Shopify's own recommendations.</p>
<h2>In the cart and on product pages</h2>
<ul class="list">
<li><b>Pairs well with</b>: choose what to suggest when a product is in the cart or being viewed. Best for accessories and refills.</li>
<li><b>Bundle discount</b>: a discount when products are bought together, as a fixed set or “any 2 of these”.</li>
<li><b>Quantity break</b>: buy more, save more on the same product or a group of products.</li>
<li><b>Free gift</b>: a gift added at $0 when the cart reaches an amount, with up to 3 levels and an optional choice of gifts. See <a href="help-free-gifts-and-codes.html">free gifts and codes</a>.</li>
<li><b>Add-on</b>: a one-tick extra above the checkout button, such as gift wrap.</li>
<li><b>Spend more, save more</b>: a percentage off orders over an amount, shown on the rewards bar.</li>
<li><b>Upgrade</b>: offers a better version of an item already in the cart.</li>
</ul>
<h2>Let shoppers build a bundle</h2>
<ol class="list">
<li>Create a mix-and-match bundle. Choose whether to count units or different products and set the quantities and discounts for each tier.</li>
<li>In Shopify’s theme editor, add the <b>Build a bundle</b> app block and enter the offer’s name. You can group items by product type and show a summary with progress, savings and the bundle total.</li>
<li>Preview the bundle and test a cart below and above each tier before going live.</li>
</ol>
<h2>After checkout</h2>
<ul class="list">
<li><b>Thank-you page offer</b>: a product recommendation on the order confirmation with a link to the storefront. Requires the thank-you app block and applicable Shopify permissions.</li>
<li><b>After payment</b>: an offer between payment and order confirmation for eligible orders. The shopper sees the additional charge before adding the product to the same order. You can configure a second offer to show if the shopper declines the first. Live stores need Shopify approval and must choose MorePerCart as the post-purchase app in checkout settings.</li>
</ul>
<h2>Timing and targeting</h2>
<p>Any offer can have a start and end date. The Offers page also lists seasonal offers with dates set, and starting offers for your kind of store.</p>
<p>For a <b>Pairs well with</b> offer, you can match a product tag, vendor or collection in the cart and limit the offer by cart item count or day of the week. Day rules use your store’s time zone.</p>
<p>Which offer types your plan includes is shown on the Plans page.</p>
""")

page("help-analytics.html", "Read your offer reports", "How to read MorePerCart Analytics, compare sales by placement, export CSV reports and review finished A/B tests.", """
<h1>Read your offer reports</h1>
<p>Open <b>Analytics</b> in MorePerCart. Offer views and adds show how shoppers interact with suggestions. Sales figures depend on Shopify order-data access.</p>
<h2>Choose what to include</h2>
<p>Use a preset period or select <b>From</b> and <b>To</b>. Choose <b>Online store only</b> to focus on that channel, then select <b>Show</b>. Older orders with no recorded sales channel are excluded from that filter.</p>
<h2>See where shoppers added offers</h2>
<p>The placement report breaks down sales by where shoppers added the offer. Suggestions added from the Suggestions app block are reported under that block wherever you place it. After-payment sales are reported separately as estimates.</p>
<p>With report data available, use <b>Download CSV</b> for performance by offer or <b>Download order lines</b> for attributed line items.</p>
<h2>Read attribution and A/B results</h2>
<p>Direct sales count items added from an offer. Assisted sales count other purchases after a suggestion click within your chosen window, when the shopper allows tracking. You can turn <b>Count assisted sales</b> off in Settings.</p>
<p>Use <b>Finished A/B tests</b> to see past test dates and results. Compare test groups to estimate lift. The reporting totals describe sales linked to offers.</p>
""")

page("help-free-gifts-and-codes.html", "Free gifts and discount codes", "How MorePerCart free gifts are added and removed, how shoppers choose a gift, and how gifts work with discount codes.", """
<h1>Free gifts and discount codes</h1>
<h2>Before activating your first gift</h2>
<p>In Shopify, open <b>Settings → Checkout → Checkout rules</b>. Enable <b>MorePerCart gift price check</b> and confirm it is active. Installing the app alone does not activate this rule. If you cannot find it, <a href="support.html">contact support</a> before enabling gifts.</p>
<p>The rule warns shoppers when a gift is no longer free and asks them to return to the cart. It does not apply the discount itself.</p>
<h2>How free gifts work</h2>
<ul class="list">
<li>When the cart reaches the amount you set, the gift is added at $0. If the cart drops below it, the gift is removed.</li>
<li>With several levels, the gift is swapped for the next one as the cart grows.</li>
<li>You can let shoppers choose between up to 3 gifts at each level.</li>
<li>One gift per order, and the gift never counts toward its own amount.</li>
</ul>
<h2>With discount codes</h2>
<p>Review <b>Discounts → the code → Combinations</b> in Shopify. Free gifts use a product discount. Shopify checks combinations by class. If a spend reward is active, a compatible order code can still combine even when the bundle code setting is off.</p>
<h2>Test at the threshold</h2>
<p>For a $75 gift, try $74 and then $75 in eligible items. Verify the gift costs $0 at checkout. Apply each code you intend to support. Return to the cart, remove an item and confirm that the gift disappears below the threshold. Stop before payment. If a gift shows a price, pause the offer and check the rule and combinations.</p>
""")

page("help-import-pairings.html", "Moving from another cart app: import your pairings", "Bring your product pairings from another Shopify cart or upsell app into MorePerCart with a CSV file.", """
<h1>Moving from another cart app: import your pairings</h1>
<p>If your current cart or upsell app can export its product pairings, or you keep them in a spreadsheet, you can import them in one step.</p>
<h2>1. Make the CSV file</h2>
<p>One row per product, two columns:</p>
<ul class="list">
<li><b>Column 1</b>: the product in the cart.</li>
<li><b>Column 2</b>: the products to suggest, separated by <code>;</code> if there are several (up to 10).</li>
</ul>
<p>Write products as their handle (the end of the product link), the full product link, or the product ID. A header row is fine.</p>
<pre class="code">Product in cart,Suggest
house-blend,pour-over-dripper;paper-filters
https://your-store.com/products/stoneware-mug,house-blend</pre>
<p>Download the same example from the Offers page with <b>Download an example file</b>.</p>
<h2>2. Import it</h2>
<p>Offers → <b>Bring pairings from another app</b> → choose the file → <b>Import pairings</b>. Each product becomes a <b>paused</b> “Pairs well with” offer, so nothing changes on your store until you check them and switch them on.</p>
<p>Rows that couldn't be used are listed with the reason, for example a product that isn't in your store or isn't active.</p>
<h2>3. Switch off the old app</h2>
<p>Turn off the other app's cart or upsell embed in your theme editor (App embeds), so two drawers don't open. MorePerCart's Home page warns you if it sees another cart app switched on.</p>
""")

page("help-languages.html", "Languages and currencies", "MorePerCart's shopper languages, translations and multi-currency support.", """
<h1>Languages and currencies</h1>
<h2>For shoppers</h2>
<p>The cart drawer's built-in wording comes in English, Spanish, French, German, Italian, Portuguese and Dutch, and follows your store's language. Change any wording in Settings, and add a translation for each language your store sells in. Wording you change yourself is never overwritten.</p>
<h2>Currencies</h2>
<p>Amounts in the drawer, the free-shipping bar and gift goals follow the shopper's currency when you sell in several currencies with Shopify Markets.</p>
<h2>For you</h2>
<p>The MorePerCart admin is available in English, Spanish, French and German and follows your Shopify admin language.</p>
""")

page("help-drawer-not-showing.html", "The cart drawer isn't showing", "Troubleshooting when the MorePerCart cart drawer doesn't open on your Shopify store.", """
<h1>The cart drawer isn't showing</h1>
<p>Work through these in order. MorePerCart's Home page also checks most of them for you.</p>
<ol class="list">
<li><b>Is the app embed on?</b> Theme editor → App embeds → MorePerCart cart drawer must be switched on, in your <b>published</b> theme. Publishing a new theme needs it switched on again.</li>
<li><b>Is preview mode on?</b> In Cart drawer → Show to, check whether you selected Theme editor and preview link. Open the preview link in the same tab or use the theme editor.</li>
<li><b>Is another cart app on?</b> Two cart drawers can fight over the cart. Turn off the one you don't want in App embeds.</li>
<li><b>Does the drawer setting allow it?</b> Settings → the cart drawer must be on.</li>
<li><b>Still nothing?</b> Your theme's own cart takes over whenever MorePerCart can't run, so shoppers can always buy. Email <a href="mailto:help@morepercart.com">help@morepercart.com</a> with your store address and we'll reply within 1 business day.</li>
</ol>
""")

page("compare.html", "What to compare in a cart upsell app", "A practical checklist for choosing a Shopify cart drawer and upsell app: pricing model, speed, theme fit, checkout safety, data, support and switching.", """
<h1>What to compare in a cart upsell app</h1>
<p>Most cart upsell apps look alike in screenshots. These are the differences that matter after you install. We've written down where MorePerCart stands on each, so you can compare like for like.</p>
<h2>1. How you pay</h2>
<p>Some apps charge a flat monthly price; others take a share of the revenue they help create, which grows with your store. Work out both at your expected volume. <b>MorePerCart:</b> flat monthly plans billed by Shopify, never a percentage of sales.</p>
<h2>2. Speed</h2>
<p>Ask how large the storefront script is and when it loads. Test your store's speed with the app on and off. <b>MorePerCart:</b> the cart scripts load after the page. The drawer opens as an overlay.</p>
<h2>3. Fit with your theme</h2>
<p>Look for theme app extensions (nothing left in your theme after uninstalling) and for styling that matches your fonts and colours. <b>MorePerCart:</b> theme app extensions only, with “Match my theme” in one click.</p>
<h2>4. What happens when something breaks</h2>
<p>A cart app sits between shoppers and checkout. Ask what shoppers see if the app fails. <b>MorePerCart:</b> test the theme cart fallback and review the status on Home.</p>
<h2>5. Shopper data</h2>
<p>Check what the app stores about your customers. <b>MorePerCart:</b> order reporting uses order details. Optional signups can send consented contact information to Shopify or Klaviyo. See the <a href="privacy.html">Privacy Policy</a>.</p>
<h2>6. Support</h2>
<p>Look at recent reviews for reply times and how bugs were handled. <b>MorePerCart:</b> real people in Arizona reply within 1 business day, usually much sooner. In-app help and free setup calls are available.</p>
<h2>7. Switching</h2>
<p>Ask how you get your setup in and out. <b>MorePerCart:</b> import product pairings from a CSV (<a href="help-import-pairings.html">how</a>), and copy settings between your stores.</p>
<h2>8. Try before shoppers see it</h2>
<p><b>MorePerCart:</b> preview the drawer in the theme editor or share a link with testers. Anyone with that link can view it. <a href="help-getting-started.html">Review preview limits</a> before testing.</p>
""")

EXTRA_CSS = """<style>
.doc ol.list,.doc ul.list{padding-left:1.3em}.doc .list li{margin:0 0 10px;line-height:1.55}
.doc pre.code{background:#f5f5f7;border-radius:12px;padding:14px 16px;white-space:pre-wrap;word-break:break-word;font-size:14px;line-height:1.5}
.doc code{background:#f5f5f7;border-radius:6px;padding:1px 6px}
.crumb{font-size:14px;margin:0 0 8px}.crumb a{color:inherit}
</style>
"""

for slug, (title, desc, body) in PAGES.items():
    head = HEAD
    search_titles = {
        "help.html": "Shopify cart drawer and upsell help",
        "help-getting-started.html": "Set up MorePerCart on Shopify",
        "help-offers.html": "Shopify upsells, bundles and free gifts explained",
        "help-analytics.html": "Track Shopify upsell revenue and A/B tests",
        "help-drawer-not-showing.html": "Fix a missing Shopify cart drawer",
        "help-free-gifts-and-codes.html": "Free gifts and discount codes on Shopify",
        "help-import-pairings.html": "Import product pairings from another cart app",
        "help-languages.html": "Shopify cart drawer languages and currencies",
        "compare.html": "How to choose a Shopify cart upsell app",
    }
    label = search_titles.get(slug, title)
    trail = [("MorePerCart", "")]
    if slug.startswith("help-"):
        trail.append(("Help center", "help.html"))
    trail.append((title, slug))
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList",
              "itemListElement": [{"@type": "ListItem", "position": n, "name": name,
                                   "item": "https://morepercart.com/" + path}
                                  for n, (name, path) in enumerate(trail, 1)]}
    meta = (
        f"<title>{html.escape(label)} | MorePerCart</title>\n"
        f'<meta name="description" content="{html.escape(desc)}">\n'
    )
    meta += f'<script type="application/ld+json">{json.dumps(crumbs)}</script>\n'
    rest = base[base.index("</title>") + len("</title>\n") : base.index("</head>")]
    rest = re.sub(r'<meta name="description"[^>]*>\n?', "", rest)
    rest = rest.replace('href="https://morepercart.com/support.html"', f'href="https://morepercart.com/{slug}"')
    crumb = '' if slug in ("help.html", "compare.html") else '<p class="crumb"><a href="help.html">Help center</a></p>\n'
    if slug == "help-offers.html":
        body += """
<h2>Which offer fits your cart?</h2>
<p>Start with the decision your shopper is making. If they have a camera in their cart, suggest a compatible memory card. If they regularly buy several packs of film, show a quantity break instead.</p>
<p>For a threshold offer, try a cart just below the target. At $62 with a $75 free gift threshold, the shopper needs another $13. Make that amount clear and check what happens if they remove an item.</p>
<p>Before launch, <a href="help-free-gifts-and-codes.html">check how gifts work with discount codes</a>. After launch, <a href="help-analytics.html">compare offer results by placement</a> before changing the next offer.</p>
"""
    out = head + meta + rest + EXTRA_CSS + CHROME_TOP + '<main class="band"><div class="doc">\n' + crumb + body.strip() + "\n</div>" + FOOT
    (ROOT / slug).write_text(out)
    print(slug)
