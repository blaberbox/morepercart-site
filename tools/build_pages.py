"""Builds the help articles and the comparison guide from support.html's header and footer.
Run from the repo root: python3 tools/build_pages.py
"""
import html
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
<p>Short, practical guides for setting up and running MorePerCart. Can't find an answer? Email <a href="mailto:help@morepercart.com">help@morepercart.com</a> and a real person replies within 1 business day.</p>
<ol class="list">
<li><a href="help-getting-started.html">Getting started in 5 minutes</a></li>
<li><a href="help-offers.html">Offer types and when to use each</a></li>
<li><a href="help-free-gifts-and-codes.html">Free gifts and discount codes</a></li>
<li><a href="help-import-pairings.html">Moving from another cart app: import your pairings</a></li>
<li><a href="help-languages.html">Languages and currencies</a></li>
<li><a href="help-drawer-not-showing.html">The cart drawer isn't showing</a></li>
</ol>
<p>Choosing an app? Read <a href="compare.html">what to compare in a cart upsell app</a>.</p>
""")

page("help-getting-started.html", "Getting started in 5 minutes", "How to install MorePerCart, switch on the cart drawer, add the product page block and test privately before shoppers see it.", """
<h1>Getting started in 5 minutes</h1>
<ol class="list">
<li><b>Install MorePerCart</b> from the Shopify App Store. You land on the app's Home page in your Shopify admin.</li>
<li><b>Switch on the cart drawer.</b> On Home, use <b>Open theme editor</b> in the setup checklist. The theme editor opens with the MorePerCart cart drawer selected under App embeds. Click <b>Save</b>.</li>
<li><b>Optional: suggestions on product pages.</b> On Home, use <b>Add product page block</b>, place the “You may also like” block under the buy button and save.</li>
<li><b>Set your free-shipping amount</b> in Settings so the progress bar matches your real shipping rates.</li>
<li><b>Test privately first.</b> In Settings → Who sees MorePerCart, choose “Only me, for testing (preview)”. Switch to “Everyone (live)” when you're happy.</li>
</ol>
<h2>Next steps</h2>
<p>Create your first offer on the Offers page, or use one of the ready-made offers built from your own orders. See <a href="help-offers.html">offer types</a>.</p>
<p>Prefer a hand? Email us to book a free 20-minute setup call.</p>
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
<h2>After checkout</h2>
<ul class="list">
<li><b>Thank-you page offer</b>: one product suggestion on the order status page.</li>
<li><b>After payment</b>: a one-tap offer between payment and the order confirmation. The shopper adds the product to the same order without re-entering card details. Requires choosing MorePerCart as the post-purchase page in Shopify's checkout settings.</li>
</ul>
<h2>Dates and seasons</h2>
<p>Any offer can have a start and end date. The Offers page also lists seasonal offers with dates set, and starting offers for your kind of store.</p>
<p>Which offer types your plan includes is shown on the Plans page.</p>
""")

page("help-free-gifts-and-codes.html", "Free gifts and discount codes", "How MorePerCart free gifts are added and removed, how shoppers choose a gift, and how gifts work with discount codes.", """
<h1>Free gifts and discount codes</h1>
<h2>How free gifts work</h2>
<ul class="list">
<li>When the cart reaches the amount you set, the gift is added at $0. If the cart drops below it, the gift is removed.</li>
<li>With several levels, the gift is swapped for the next one as the cart grows.</li>
<li>You can let shoppers choose between up to 3 gifts at each level.</li>
<li>One gift per order, and the gift never counts toward its own amount.</li>
</ul>
<h2>With discount codes</h2>
<p>Shoppers can enter codes in the cart (switch on the discount code box in Settings). The free gift is a Shopify automatic discount, so it stays free when the shopper's code is set to combine with product discounts in Shopify (Discounts → the code → Combinations).</p>
<p>Bundle deals don't stack with codes unless you switch that on in Settings.</p>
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
<li><b>Is preview mode on?</b> In Settings → Who sees MorePerCart, “Only me” hides the drawer from everyone else.</li>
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
<p>Ask how large the storefront script is and when it loads. Test your store's speed with the app on and off. <b>MorePerCart:</b> about 20&nbsp;KB, loaded after your page; the drawer opens as an overlay so nothing on the page shifts.</p>
<h2>3. Fit with your theme</h2>
<p>Look for theme app extensions (nothing left in your theme after uninstalling) and for styling that matches your fonts and colours. <b>MorePerCart:</b> theme app extensions only, with “Match my theme” in one click.</p>
<h2>4. What happens when something breaks</h2>
<p>A cart app sits between shoppers and checkout. Ask what shoppers see if the app fails. <b>MorePerCart:</b> your theme's own cart takes over, and Home tells you.</p>
<h2>5. Shopper data</h2>
<p>Check what the app stores about your customers. <b>MorePerCart:</b> no shopper names, emails, addresses or payment details; see the <a href="privacy.html">Privacy Policy</a>.</p>
<h2>6. Support</h2>
<p>Look at recent reviews for reply times and how bugs were handled. <b>MorePerCart:</b> real people, reply within 1 business day, and free setup calls.</p>
<h2>7. Switching</h2>
<p>Ask how you get your setup in and out. <b>MorePerCart:</b> import product pairings from a CSV (<a href="help-import-pairings.html">how</a>), and copy settings between your stores.</p>
<h2>8. Try before shoppers see it</h2>
<p><b>MorePerCart:</b> preview mode shows the drawer only to you, and settings history lets you undo any change.</p>
""")

EXTRA_CSS = """<style>
.doc ol.list,.doc ul.list{padding-left:1.3em}.doc .list li{margin:0 0 10px;line-height:1.55}
.doc pre.code{background:#f5f5f7;border-radius:12px;padding:14px 16px;white-space:pre-wrap;word-break:break-word;font-size:14px;line-height:1.5}
.doc code{background:#f5f5f7;border-radius:6px;padding:1px 6px}
.crumb{font-size:14px;margin:0 0 8px}.crumb a{color:inherit}
</style>
"""

for slug, (title, desc, body) in PAGES.items():
    head = re.sub(r'<meta name="claude:search"[^>]*>\n?', "", HEAD)
    meta = (
        f"<title>{html.escape(title)} | MorePerCart</title>\n"
        f'<meta name="description" content="{html.escape(desc)}">\n'
    )
    rest = base[base.index("</title>") + len("</title>\n") : base.index("</head>")]
    rest = re.sub(r'<meta name="claude:search"[^>]*>\n?', "", rest)
    rest = rest.replace('href="https://morepercart.com/support.html"', f'href="https://morepercart.com/{slug}"')
    crumb = '' if slug in ("help.html", "compare.html") else '<p class="crumb"><a href="help.html">Help center</a></p>\n'
    out = head + meta + rest + EXTRA_CSS + CHROME_TOP + '<main class="band"><div class="doc">\n' + crumb + body.strip() + "\n</div>" + FOOT
    (ROOT / slug).write_text(out)
    print(slug)
