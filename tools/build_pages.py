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
<p>Start with setup or pick a question below. Still stuck? Email <a href="mailto:help@morepercart.com">help@morepercart.com</a> and a real person in Arizona replies within 1 business day, usually much sooner.</p>
<ol class="list">
<li><a href="help-getting-started.html">Set up your first cart</a></li>
<li><a href="help-offers.html">Which offer should I use?</a></li>
<li><a href="help-analytics.html">Read your offer reports</a></li>
<li><a href="help-free-gifts-and-codes.html">Free gifts and discount codes</a></li>
<li><a href="help-import-pairings.html">Import product suggestions from a spreadsheet</a></li>
<li><a href="help-languages.html">Languages and currencies</a></li>
<li><a href="help-drawer-not-showing.html">The cart drawer isn't showing</a></li>
</ol>
<p>Choosing an app? Read <a href="compare.html">how to compare Shopify cart apps</a>.</p>
""")

page("help-getting-started.html", "Set up your first cart", "Set up your Shopify cart, add a product suggestion and check what shoppers can see before launch.", """
<h1>Set up your first cart</h1>
<ol class="list">
<li><b>Install MorePerCart</b> from the Shopify App Store once it launches. Open the app in your Shopify admin.</li>
<li><b>Choose who sees the drawer.</b> In Cart drawer → Show to, choose <b>Theme editor and preview link</b> and save before enabling the embed. Anyone who opens the link can see the drawer in that tab.</li>
<li><b>Switch on the cart drawer.</b> On Home, use <b>Open theme editor</b> in the setup checklist. The theme editor opens with the MorePerCart cart drawer selected under App embeds. Click <b>Save</b>.</li>
<li><b>Optional product suggestions</b> On Home, use <b>Add product page block</b> and add “You may also like” to your product template. For example, show straps on a bag page or in a popup after someone adds the bag. Choose a grid, list or carousel, set the columns for phones and computers, then save.</li>
<li><b>Set your free-shipping amount</b> in Settings. If your store offers free shipping at $75, enter $75 so the cart shows the right amount.</li>

</ol>
<h2>Before testing checkout</h2>
<p>Preview controls who sees the cart. <strong>Orders are real.</strong> Once your settings update, preview stops new gifts and pauses bundle builders, other discounts and offers at checkout or after payment. An existing gift rule can still discount a gift in the cart. Check the total and stop before placing the order.</p>
<p>When ready for shoppers, select <b>Everyone (live)</b> and save. If you offer gifts, <a href="help-free-gifts-and-codes.html">enable the gift price check</a> before activating them.</p>
<h2>Next steps</h2>
<p>On the Offers page, try suggesting a strap with a bag. You can also start with an offer based on past orders if order data is available. See <a href="help-offers.html">offer types</a>.</p>
<p>Use the Computer and Phone views in the cart drawer preview to check how your settings fit before going live.</p>
<p>Prefer a hand? Email us to request a free setup call and we’ll reply to arrange a time.</p>
""")

page("help-offers.html", "Which offer should I use?", "See how to suggest a strap with a bag, offer a discount on a set, add a free gift or show one more item after payment.", """
<h1>Which offer should I use?</h1>
<p>Create offers on the Offers page with <b>Create offer</b>. Without any offers, the cart drawer still suggests products using Shopify's own recommendations.</p>
<h2>In the cart and on product pages</h2>
<ul class="list">
<li><b>Pairs well with</b> — Show a matching strap when someone views a bag or adds it to the cart.</li>
<li><b>Bundle discount</b> — Offer 10% off a bag and strap together, or let shoppers pick any two accessories.</li>
<li><b>Quantity break</b> — Give 15% off three pairs of socks. Count one product or a group of products.</li>
<li><b>Free gift</b> — Add a gift at $0 when shoppers spend enough. Set up to three levels and let shoppers choose a gift. See <a href="help-free-gifts-and-codes.html">free gifts and codes</a>.</li>
<li><b>Add-on</b> — Let shoppers check a box to add $8 gift wrap before checkout.</li>
<li><b>Spend more, save more</b> — Show “Spend $100, save 10%” on the rewards bar.</li>
<li><b>Upgrade</b> — Let shoppers switch from a small bag to a larger one in the cart.</li>
</ul>
<h2>Let shoppers build a bundle</h2>
<ol class="list">
<li>Choose whether two identical items count as a set or shoppers need two different products. Try 10% off two and 15% off three.</li>
<li>In Shopify’s theme editor, add the <b>Build a bundle</b> app block and enter the offer’s name. You can group items by product type and show a summary with progress, savings and the bundle total.</li>
<li>Preview the bundle. Try one, two and three items to check each price before launch.</li>
</ol>
<h2>After checkout</h2>
<ul class="list">
<li><b>Thank-you page offer</b> — Suggest filters on the confirmation page after someone buys coffee. The link takes them back to your store. You need the thank-you page block and the right Shopify permissions.</li>
<li><b>After payment</b> — On eligible orders, offer a coffee sampler before the confirmation page. Shoppers see the extra charge before adding it to the same order. If they decline, you can offer something else. Live stores need Shopify approval and must select MorePerCart as the post-purchase app in checkout settings.</li>
</ul>
<h2>Choose who sees an offer and when</h2>
<p>Give an offer a start and end date. For example, run a gift offer for one weekend. The Offers page includes seasonal examples and ideas for your type of store.</p>
<p>For a <b>Pairs well with</b> offer, you can match a product tag, vendor or collection in the cart and limit the offer by cart item count or day of the week. Day rules use your store’s time zone.</p>
<p>Which offer types your plan includes is shown on the Plans page.</p>
""")

page("help-analytics.html", "Read your offer reports", "See which suggestions shoppers add and buy, download reports and compare two offers in MorePerCart.", """
<h1>Read your offer reports</h1>
<p>Open <b>Analytics</b> in MorePerCart. See how often shoppers saw an offer and added the item. To show sales, the app needs access to Shopify orders.</p>
<h2>Choose what to include</h2>
<p>Use a preset period or select <b>From</b> and <b>To</b>. Choose <b>Online store only</b> to focus on that channel, then select <b>Show</b>. Older orders with no recorded sales channel are excluded from that filter.</p>
<h2>See where shoppers added offers</h2>
<p>If shoppers add sunglasses from the cart, look under the cart in your report. If they use the Suggestions block, look under that block wherever you put it. Sales after payment appear separately as estimates.</p>
<p>With report data available, use <b>Download CSV</b> for performance by offer or <b>Download order lines</b> to see individual items linked to offers.</p>
<h2>Which sales count?</h2>
<p>A shopper adds suggested sunglasses and buys them. That’s a direct sale. If they click a suggestion and buy something else within the time you set, that can count as an assisted sale if they allow tracking. You can turn <b>Count assisted sales</b> off in Settings.</p>
<p>Use <b>Finished A/B tests</b> to compare two versions over the same dates. For example, did more shoppers buy a strap or sunglasses with their bag? Sales linked to an offer don’t tell you how many would have happened anyway.</p>
""")

page("help-free-gifts-and-codes.html", "Free gifts and discount codes", "How MorePerCart free gifts are added and removed, how shoppers choose a gift, and how gifts work with discount codes.", """
<h1>Free gifts and discount codes</h1>
<h2>Before activating your first gift</h2>
<p>In Shopify, open <b>Settings → Checkout → Checkout rules</b>. Enable <b>MorePerCart gift price check</b> and confirm it is active. Installing the app alone does not activate this rule. If you cannot find it, <a href="support.html">contact support</a> before enabling gifts.</p>
<p>If a gift shows a price at checkout, this rule warns shoppers to go back to the cart. The rule itself doesn’t make the gift free.</p>
<h2>How free gifts work</h2>
<ul class="list">
<li>When the cart reaches the amount you set, the gift is added at $0. If the cart drops below it, the gift is removed.</li>
<li>For example, give a cloth at $400. At $700, replace it with a case.</li>
<li>You can let shoppers choose between up to 3 gifts at each level.</li>
<li>Each order gets one gift. Its price never helps the shopper qualify.</li>
</ul>
<h2>With discount codes</h2>
<p>Review <b>Discounts → the code → Combinations</b> in Shopify. Gifts use a product discount. Shopify checks which types of discounts can work together. For example, a code for 10% off the order may still work with a spending reward even if you turn off codes for bundles.</p>
<h2>Try a cart just below the gift amount</h2>
<p>If the gift starts at $75, try $74 and then $75 in products that count. At $75, check that the gift costs $0 at checkout. Try each code. Remove an item and check that the gift disappears below $75. Stop before payment. If the gift shows a price, pause the offer and check the rule and discount settings.</p>
""")

page("help-import-pairings.html", "Import product suggestions from a spreadsheet", "Bring your product pairings from another Shopify cart or upsell app into MorePerCart with a CSV file.", """
<h1>Import product suggestions from a spreadsheet</h1>
<p>Already have a list of products that go together? Save it as a CSV file. You can also use an export from another cart app.</p>
<h2>1. Make the CSV file</h2>
<p>One row per product, two columns:</p>
<ul class="list">
<li><b>Column 1</b>: the product in the cart.</li>
<li><b>Column 2</b>: the products to suggest, separated by <code>;</code> if there are several (up to 10).</li>
</ul>
<p>Use the end of a product link (its handle), the full link or the product ID. You can include column names. In this example, someone buying house blend sees a dripper and paper filters.</p>
<pre class="code">Product in cart,Suggest
house-blend,pour-over-dripper;paper-filters
https://your-store.com/products/stoneware-mug,house-blend</pre>
<p>On the Offers page, select <b>Download an example file</b>.</p>
<h2>2. Import it</h2>
<p>Offers → <b>Bring pairings from another app</b> → choose the file → <b>Import pairings</b>. Each product becomes a <b>paused</b> “Pairs well with” offer, so nothing changes on your store until you check them and switch them on.</p>
<p>If a row fails, you’ll see why. For example, a product may be missing or inactive.</p>
<h2>3. Switch off the old app</h2>
<p>In the theme editor, open App embeds and switch off the old cart. Otherwise shoppers may see two carts open. Check Home for warnings about other cart apps.</p>
""")

page("help-languages.html", "Languages and currencies", "MorePerCart's shopper languages, translations and multi-currency support.", """
<h1>Languages and currencies</h1>
<h2>For shoppers</h2>
<p>A shopper browsing your store in French sees the cart in French. The cart also supports English, Spanish, German, Italian, Portuguese and Dutch. In Settings, edit the text and add translations for each store language. Your edits stay in place.</p>
<h2>Currencies</h2>
<p>If you sell in multiple currencies with Shopify Markets, a shopper paying in euros sees prices, free shipping amounts and gift goals in euros too.</p>
<h2>For you</h2>
<p>The MorePerCart admin is available in English, Spanish, French and German and follows your Shopify admin language.</p>
""")

page("help-drawer-not-showing.html", "The cart drawer isn't showing", "Troubleshooting when the MorePerCart cart drawer doesn't open on your Shopify store.", """
<h1>The cart drawer isn't showing</h1>
<p>Start on the app’s Home page. It checks most of these settings for you.</p>
<ol class="list">
<li><b>Is the app embed on?</b> Theme editor → App embeds → MorePerCart cart drawer must be switched on, in your <b>published</b> theme. Publishing a new theme needs it switched on again.</li>
<li><b>Is preview mode on?</b> Under Cart drawer → Show to, check for “Theme editor and preview link”. If selected, the drawer appears only in the editor or in the tab where you opened the link.</li>
<li><b>Is another cart app on?</b> If two carts open, turn off the one you don’t want under App embeds.</li>
<li><b>Does the drawer setting allow it?</b> Settings → the cart drawer must be on.</li>
<li><b>Still nothing?</b> If MorePerCart can’t run, check that your store’s original cart opens and lets you check out. Still stuck? Email <a href="mailto:help@morepercart.com">help@morepercart.com</a> with your store address and we'll reply within 1 business day.</li>
</ol>
""")

page("compare.html", "How to choose a Shopify cart app", "A practical checklist for choosing a Shopify cart drawer and upsell app: pricing model, speed, theme fit, checkout safety, data, support and switching.", """
<h1>How to choose a Shopify cart app</h1>
<p>Try the same order in each app. Add an item, apply a discount and open checkout. Then compare the cost, setup and support.</p>
<h2>1. How you pay</h2>
<p>Compare monthly fees at your usual sales volume. If an app takes 1% of $5,000 in sales, that costs $50. <b>MorePerCart:</b> flat monthly plans billed by Shopify, never a percentage of sales.</p>
<h2>2. Speed</h2>
<p>Ask how large the storefront script is and when it loads. Test your store's speed with the app on and off. <b>MorePerCart:</b> the cart scripts load after the page. The drawer opens as an overlay.</p>
<h2>3. Fit with your theme</h2>
<p>Check whether the cart matches your store and whether removing the app leaves code behind. <b>MorePerCart:</b> choose “Match my theme” to copy your store’s look. Shopify removes the app’s theme extensions when you uninstall.</p>
<h2>4. What happens when something breaks</h2>
<p>A cart app sits between shoppers and checkout. Ask what shoppers see if the app fails. <b>MorePerCart:</b> check the Home page for warnings. Test that your store’s original cart opens if the app can’t run.</p>
<h2>5. Shopper data</h2>
<p>Check what the app stores about your customers. <b>MorePerCart:</b> reports use order details. Shoppers who opt in can share contact details with Shopify or Klaviyo. See the <a href="privacy.html">Privacy Policy</a>.</p>
<h2>6. Support</h2>
<p>Look at recent reviews for reply times and how bugs were handled. <b>MorePerCart:</b> real people in Arizona reply within 1 business day, usually much sooner. In-app help and free setup calls are available.</p>
<h2>7. Switching</h2>
<p>Can you reuse the products you already recommend together? <b>MorePerCart:</b> import product pairings from a CSV (<a href="help-import-pairings.html">how</a>), and copy settings between your stores.</p>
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
<p>If a free gift starts at $75, try a $62 cart. The shopper should see that they need $13 more. Remove an item and check that the amount updates.</p>
<p>Before launch, <a href="help-free-gifts-and-codes.html">check how gifts work with discount codes</a>. After launch, <a href="help-analytics.html">see where shoppers added each item</a> before changing the next offer.</p>
"""
    out = head + meta + rest + EXTRA_CSS + CHROME_TOP + '<main class="band"><div class="doc">\n' + crumb + body.strip() + "\n</div>" + FOOT
    # Preserve the display name without changing schema identifiers or URLs.
    out = re.sub(r'<script.*?</script>|MorePerCart(?!™)', lambda m: m[0] if m[0].startswith('<script') else 'MorePerCart™', out, flags=re.S)
    (ROOT / slug).write_text(out)
    print(slug)
