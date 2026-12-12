"""Pages added 2026-12-04 (site audit): the Store Locator page, What's new, privacy, terms, 404,
and the /apps/ redirect. Called from build-site.py: site_pages.build(HOME_CSS, write).

Facts on the app page come from the live App Store listing (read 2026-12-04) and the app docs.
Prices change: re-read https://apps.shopify.com/convertcpg-where-to-buy before editing PLANS.
"""
import html
import json

from site_layout import head, header, tail, LISTING, pic

APP_IMG = "/assets/apps/locator/"
PRICES_READ = "December 4, 2026"
PLANS = [  # name, monthly, yearly, stores, note
    ("Free", "$0", None, "25", "Store finder, “Find it at”, spreadsheet upload, chat and email support"),
    ("Starter", "$9.99", "$95.90", "250", "Everything in Free"),
    ("Growth", "$19.99", "$191.90", "2,500", "Everything in Starter"),
    ("Scale", "$39.99", "$383.90", "10,000", "Everything in Growth"),
]

PAGE_CSS = """<style>
.feat{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.feat article{padding:28px;border:1px solid var(--line);border-radius:18px;background:var(--paper)}
.feat h3{margin:0 0 10px;font-family:var(--serif);font-weight:400;font-size:24px;line-height:1.2}
.feat p{margin:0;font-size:16px;line-height:1.6;color:var(--text-2)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.two h3{margin:16px 0 8px;font-family:var(--serif);font-weight:400;font-size:28px}
.two p{margin:0;font-size:17px;line-height:1.65;color:var(--text-2)}
.plans{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.plans article{display:flex;flex-direction:column;gap:8px;padding:26px;border:1px solid var(--line);border-radius:18px;background:var(--paper)}
.plans h3{margin:0;font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:var(--sand-text)}
.plans .price{font-family:var(--serif);font-size:40px;line-height:1}
.plans .price small{font-family:var(--sans);font-size:15px;color:var(--muted)}
.plans p{margin:0;font-size:15px;line-height:1.55;color:var(--text-2)}
.plans .stores{font-size:17px;font-weight:600;color:var(--ink)}
.fine{margin:18px 0 0;font-size:14px;line-height:1.6;color:var(--muted)}
.fit-list{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.fit-list > div{padding:28px;border-radius:18px;background:var(--paper);border:1px solid var(--line)}
.fit-list h3{margin:0 0 12px;font-family:var(--serif);font-weight:400;font-size:26px}
.fit-list ul{margin:0;padding-left:20px;font-size:16px;line-height:1.7;color:var(--text-2)}
.steps5{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;counter-reset:s}
.steps5 li{counter-increment:s;padding:24px 20px;border-top:1px solid var(--ink)}
.steps5 li::before{content:"0" counter(s);display:block;font-family:var(--serif);font-size:22px;color:#7F6139;margin-bottom:8px}
.steps5 strong{display:block;font-size:17px;margin-bottom:6px}
.steps5 span{font-size:15px;line-height:1.55;color:var(--text-2)}
.log{max-width:820px}
.log section{padding:36px 0;border-top:1px solid var(--edge)}
.log section:first-child{border-top:0;padding-top:0}
.log h2{margin:0 0 6px;font-family:var(--serif);font-weight:400;font-size:32px}
.log .tagline{margin:0 0 18px;color:var(--muted);font-size:15px}
.log ul{margin:0;padding-left:20px;font-size:17px;line-height:1.7;color:var(--text-2)}
.log li{margin:8px 0}
.legal .updated{color:var(--muted);font-size:15px}
.legal .summary{padding:24px 28px;border-radius:16px;background:var(--tint);margin:0 0 40px}
.legal .summary ul{margin:0}
.nf{min-height:60vh;display:flex;flex-direction:column;justify-content:center;gap:20px;padding:96px var(--gutter)}
.nf ul{list-style:none;padding:0;margin:8px 0 0;display:flex;flex-wrap:wrap;gap:12px}
@media (max-width:900px){
.feat,.two,.plans,.fit-list{grid-template-columns:minmax(0,1fr)}
.steps5{grid-template-columns:minmax(0,1fr)}
}
</style>
"""


def e(s):
    return html.escape(s)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>\n"


def crumbs(*items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": "https://convertcpg.com" + u} for i, (n, u) in enumerate(items)]}


# ---------------------------------------------------------------- Store Locator page
FEATURES = [
    ("Search by ZIP, city or location", "Shoppers type a ZIP code or a city, or use their location. Suggestions appear as they type, including neighborhoods of big US cities."),
    ("List and map, side by side", "The nearest stores in a list with distance, address, phone and directions, next to a map with numbered pins."),
    ("Only the stores that carry it", "Tick what each retailer sells once. Every store of that retailer follows. A single store can have its own list too."),
    ("“Find it at” on product pages", "Each product page shows the retailers that sell that product, with a button to find a store nearby."),
    ("Spreadsheet upload", "Upload up to 5,000 stores per file. We check every row first and show what we found. Download your stores, edit, upload again to update."),
    ("Placed on the map for you", "Stores in the US, Canada and Mexico are placed from their address. Any store whose spot looks off is flagged so you can check it."),
    ("No map account or key", "The map and address lookup are built in. Prefer Google Maps? You can add your own Google key."),
    ("Hide a store", "Take a store off the finder without deleting it. It stays saved for later."),
    ("Make it look like your store", "Pick the map style, marker color, layout and how “Find it at” looks. Miles or kilometers."),
]

FAQ = [
    ("Do I need a Google Maps key or a map account?",
     "No. The map and the address lookup are built in. If you would rather show Google Maps, you can add your own Google key in the app."),
    ("Which countries does it work in?",
     "The map works everywhere. Stores in the US, Canada and Mexico are placed on the map from their address. For a store anywhere else, enter its latitude and longitude."),
    ("Can I show only the stores that carry a certain product?",
     "Yes. Tick the products each retailer sells, and every store of that retailer follows. Shoppers can filter by product, and “Find it at” on a product page only lists the retailers that sell it."),
    ("I already have a store locator page. Can I keep it?",
     "Yes. Keep the page and its web address, pick it in setup step 4, then remove your old locator from it. The Installation tab in the app walks you through it."),
    ("Can I move my stores over from Stockist?",
     "Yes. Export your locations from Stockist and upload the file. We read its columns as they are, including Visible, and show you anything we skip before you save."),
    ("Is there a free plan?",
     "Yes. Free covers up to 25 stores with every feature, and shows a small ConvertCPG credit under the store finder. Paid plans hold more stores, drop the credit, and come with a 14-day free trial."),
    ("What happens to my data if I uninstall?",
     "Your retailers and stores are saved in your own Shopify store, so reinstalling brings them back. After you uninstall, Shopify asks us to delete your shop's data from our servers, and we do."),
    ("Who answers support?",
     "The people who built the app. Chat from inside the app or email support@convertcpg.com. We answer within one business day."),
]


def app_page(home_css, write):
    steps = [
        ("Add your stores", "One by one, or upload a spreadsheet."),
        ("Pick where each product is sold", "Once per retailer. Stores follow."),
        ("Add “Find it at” to product pages", "One click opens your theme editor with it added."),
        ("Set up your Where to buy page", "Pick an existing page or let the app make one."),
        ("Look at a product page", "The guide ticks off each step once shoppers can see it."),
    ]
    steps_html = "".join(f"<li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in steps)
    feats = "".join(f"<article><h3>{e(t)}</h3><p>{e(d)}</p></article>" for t, d in FEATURES)
    plans = "".join(
        f'<article><h3>{e(n)}</h3><div class="price">{m}<small>{" / month" if m != "$0" else ""}</small></div>'
        f'<p class="stores">Up to {s} stores</p>'
        + (f"<p>or {y} a year, 20% less</p>" if y else "<p>No charge. Shows a small ConvertCPG credit under the store finder.</p>")
        + f"<p>{e(note)}</p>"
        + ("<p>14-day free trial</p>" if m != "$0" else "")
        + "</article>" for n, m, y, s, note in PLANS)
    faq = "".join(f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for i, (q, a) in enumerate(FAQ))
    finder = pic(APP_IMG + "finder", "A Where to buy page: search for ZIP 78701 with a list of nearby stores and their retailers next to a map with numbered pins",
                 1600, 900, [800, 1200, 1600], "(max-width: 900px) calc(100vw - 32px), 620px", lazy=False, high=True)
    fia = pic(APP_IMG + "find-it-at", "A product page with “Find it in stores at” listing five retailers and a “Find a store near me” button",
              1600, 900, [800, 1200, 1600], "(max-width: 900px) calc(100vw - 32px), 600px")
    products = pic(APP_IMG + "admin-products", "The Products page in the app: products in rows, retailers in columns, with a tick where a retailer sells the product",
                   1600, 900, [800, 1200, 1600], "(max-width: 900px) calc(100vw - 32px), 600px")
    home_shot = pic(APP_IMG + "admin-home", "The app's home page in the Shopify admin: the setup guide with all five steps done, and 307 stores across 8 retailers",
                    1600, 900, [800, 1200, 1600], "(max-width: 900px) calc(100vw - 32px), 600px")
    body = f"""{header('app')}
<main id="content">
<section class="home-hero">
<div>
<div class="app-lockup"><img src="{APP_IMG}icon.png" alt="" width="56" height="56"><div><strong>ConvertCPG Store Locator</strong><span>Shopify app · Launched December 1, 2026</span></div></div>
<h1>A Where to buy page for brands sold in stores.</h1>
<p class="lead">Shoppers search by ZIP code, city or their location and see the nearest stores that carry the product they want. Built for brands sold in grocery, pharmacy and specialty retail.</p>
<div class="buttons"><a class="button" href="{LISTING}">Install on Shopify</a><a class="button button--ghost" href="/apps/where-to-buy/docs/">Read the docs</a></div>
<div class="home-hero__micro"><span>Free up to 25 stores</span><span>No map account or API key</span><span>US, Canada and Mexico</span></div>
</div>
<figure class="shot">{finder}</figure>
</section>

<section class="section section--tint">
<div class="section-head"><h2 class="h2" style="max-width:640px">Two pieces, both from your theme editor.</h2><p>The app adds blocks you place in your theme. It never changes your theme's code.</p></div>
<div class="two">
<div><figure class="shot">{finder.replace(' fetchpriority="high"', '').replace('<img ', '<img loading="lazy" ')}</figure><h3>The store finder</h3><p>Goes on your Where to buy page. A search box, the nearest stores in a list and a map, with filters for distance, retailer and product.</p></div>
<div><figure class="shot">{fia}</figure><h3>“Find it at”</h3><p>Goes on your product pages. It lists the retailers that sell that product, with a “Find a store near me” button that opens your store finder.</p></div>
</div>
</section>

<section class="section">
<div class="section-head"><h2 class="h2" style="max-width:640px">What it does.</h2><p>Every feature is on every plan, including Free.</p></div>
<div class="feat">{feats}</div>
</section>

<section class="section section--tint">
<div class="section-head"><h2 class="h2" style="max-width:640px">Live in five steps.</h2><p>A setup guide in the app walks you through them.</p></div>
<ol class="steps5">{steps_html}</ol>
<div class="two" style="margin-top:48px">
<figure class="shot">{home_shot}</figure>
<figure class="shot">{products}</figure>
</div>
</section>

<section class="section" id="pricing">
<div class="section-head"><h2 class="h2" style="max-width:640px">Pricing.</h2><p>Every plan has every feature. Paid plans hold more stores and drop the small ConvertCPG credit under the store finder.</p></div>
<div class="plans">{plans}</div>
<p class="fine">Prices as listed on the Shopify App Store on {PRICES_READ}. Billed by Shopify in US dollars every 30 days. <a href="{LISTING}">See the current listing</a>.</p>
</section>

<section class="section section--tint">
<div class="fit-list">
<div><h3>A good fit if</h3><ul>
<li>Your products sit on shelves in other people's stores: grocery, pharmacy, specialty, convenience.</li>
<li>Not every store carries every product, and shoppers ask where to find a flavor or size.</li>
<li>You have a store list in a spreadsheet, from a distributor, a broker or another locator app.</li>
</ul></div>
<div><h3>Not the right fit if</h3><ul>
<li>You need live stock counts per store. The app shows which stores carry a product, not how many are on the shelf.</li>
<li>You want a separate web page for every location.</li>
<li>Most of your stores are outside the US, Canada and Mexico. They work, but you enter each store's coordinates yourself.</li>
</ul></div>
</div>
</section>

<section class="section">
<div class="section-head"><h2 class="h2">Questions.</h2><p>More in the <a href="/apps/where-to-buy/docs/">docs</a>. Every update is on <a href="/apps/where-to-buy/whats-new/">What's new</a>.</p></div>
<div class="faq">{faq}</div>
</section>

<section class="final">
<h2>Show shoppers where to buy you.</h2>
<p>Free up to 25 stores. A setup guide walks you through every step.</p>
<div class="buttons" style="justify-content:center"><a class="button button--light" href="{LISTING}">Install on Shopify</a><a class="button button--outline-light" href="/#help">Ask a question</a></div>
</section>
</main>
"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "@id": "https://convertcpg.com/apps/where-to-buy/#app", "name": "ConvertCPG Store Locator",
         "applicationCategory": "BusinessApplication", "applicationSubCategory": "Store locator", "operatingSystem": "Shopify",
         "url": "https://convertcpg.com/apps/where-to-buy/", "installUrl": LISTING, "sameAs": [LISTING],
         "description": "Show shoppers which nearby stores carry each product: a store finder for your Where to buy page and “Find it at” on product pages.",
         "datePublished": "2026-12-01",
         "image": "https://convertcpg.com" + APP_IMG + "finder.jpg",
         "publisher": {"@id": "https://convertcpg.com/#org"},
         "offers": {"@type": "AggregateOffer", "priceCurrency": "USD", "lowPrice": "0", "highPrice": "39.99", "offerCount": "4"}},
        crumbs(("Home", "/"), ("Store Locator", "/apps/where-to-buy/")),
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]}
    write("apps/where-to-buy/index.html",
          head("ConvertCPG Store Locator: Where to buy page for Shopify",
               "Show shoppers which nearby stores carry each product. A store finder for your Where to buy page and “Find it at” on product pages. Free up to 25 stores.",
               "/apps/where-to-buy/", og_image=APP_IMG + "finder.jpg", extra=jsonld(ld) + home_css + PAGE_CSS) + body + tail())


# ---------------------------------------------------------------- What's new
LOG = [
    ("December 4, 2026", "Neighborhoods and everyday city names", [
        "Search suggestions now include about 5,500 neighborhoods of US cities with 100,000 or more people, shown with their city: “Williamsburg, Brooklyn, NY”.",
        "Nashville, Louisville, Honolulu, Lexington, Boise and other cities whose official names are longer now answer to the name people use.",
        "When a name matches more than one place, shoppers are asked to pick one.",
        "A store that keeps failing to be placed on the map no longer holds up the stores behind it.",
    ]),
    ("December 3, 2026", "Suggestions as you type, and a look that matches your store", [
        "Shoppers see place suggestions as they type a city or ZIP code. A name several states share, like Brooklyn, asks which one.",
        "Customize how “Find it at” looks: button color, text color, corners and logo size, in the app or in the theme editor.",
        "San Francisco and 133 other cities are now searched from their city center.",
        "After a search, the map shows every store again, and the suggestion list never covers the results.",
        "Admin pages no longer jump while they load.",
    ]),
    ("December 3, 2026", "Store data", [
        "Hide a store from shoppers without deleting it. It stays saved and can be shown again.",
        "Store names can show the retailer first, then the store's own label: “Huck's · #391”. A one-time review suggests labels for stores you already have.",
        "Stores whose map spot looks off are flagged with the reason, and you can check them one by one on a small map.",
        "Uploads read a Visible column (Stockist's export works as it is) and a store_label column.",
    ]),
    ("December 3, 2026", "For brands that already have a store locator", [
        "Setup step 4 is now “Pick your store finder page”: choose the page you already have, or let the app make one.",
        "A new Installation tab, with a path for keeping your current Where to buy page and for switching from Stockist.",
    ]),
    ("December 2, 2026", "First fixes after launch", [
        "After a city search, shoppers see which place was searched, and rough guesses are no longer used.",
        "The setup guide's Next step bar now shows on every setup page.",
        "The store finder can find the shopper's location when the page opens. On by default, and you can turn it off.",
        "Dropdowns in the store finder keep their look on every theme.",
    ]),
    ("December 1, 2026", "Launched on the Shopify App Store", [
        "ConvertCPG Store Locator is live, with a free plan up to 25 stores.",
    ]),
]


def whats_new(write):
    secs = "".join(f'<section><h2>{e(d)}</h2><p class="tagline">{e(t)}</p><ul>' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul></section>"
                   for d, t, items in LOG)
    body = f"""{header('app')}
<main id="content">
<section class="support-hero">
<div class="eyebrow">ConvertCPG Store Locator</div>
<h1 class="display">What's new.</h1>
<p class="lead">Every update to the app, newest first. Updates reach every store on their own. There's nothing to install.</p>
</section>
<section class="section"><div class="log">{secs}</div></section>
<section class="final">
<h2>Missing something?</h2>
<p>Tell us what your store locator needs. Most of the updates above started as a merchant's message.</p>
<div class="buttons" style="justify-content:center"><a class="button button--light" href="/apps/where-to-buy/support/">Contact support</a><a class="button button--outline-light" href="{LISTING}">Install on Shopify</a></div>
</section>
</main>
"""
    ld = {"@context": "https://schema.org", "@graph": [crumbs(("Home", "/"), ("Store Locator", "/apps/where-to-buy/"), ("What's new", "/apps/where-to-buy/whats-new/"))]}
    write("apps/where-to-buy/whats-new/index.html",
          head("What's new in ConvertCPG Store Locator",
               "Every update to ConvertCPG Store Locator, the Shopify store finder for CPG brands, newest first.",
               "/apps/where-to-buy/whats-new/", og_image=APP_IMG + "finder.jpg", extra=jsonld(ld) + PAGE_CSS) + body + tail())


# ---------------------------------------------------------------- Privacy (website)
UPDATED = "December 12, 2026"

PRIVACY = f"""
<p class="updated">Last updated {UPDATED}</p>
<div class="summary"><ul>
<li>This policy covers convertcpg.com. Our Shopify app has its own policy: <a href="/apps/where-to-buy/privacy/">ConvertCPG Store Locator privacy policy</a>.</li>
<li>We use Microsoft Clarity to see how people use this site. It uses cookies. Visitors in Europe are asked first, and anyone can turn it off.</li>
<li>When you write to us or sign up for email, we keep what you send so we can reply.</li>
<li>We don't sell your personal information. We use Google Ads only to count which of our ads bring people here. We don't build ad audiences from your visit.</li>
</ul></div>

<h2>Who we are</h2>
<p>ConvertCPG is a trade name of The Mendolia Group Corp, based in West Islip, New York, USA. “We” and “us” mean The Mendolia Group Corp. You can reach us at <a href="mailto:support@convertcpg.com">support@convertcpg.com</a>.</p>

<h2>What we collect</h2>
<h3>When you visit the site</h3>
<p>We use <strong>Microsoft Clarity</strong> to understand how visitors use our pages, so we can make them better. Clarity records things like the pages you view, how you scroll, click and move the mouse, your device and browser type, and your approximate location from your IP address. It uses cookies to tell visits apart. Microsoft collects this data for us and also uses it as described in the <a href="https://www.microsoft.com/en-us/privacy/privacystatement" rel="noopener">Microsoft Privacy Statement</a>.</p>
<p>We also use <strong>Google Analytics</strong> to count visits and see which pages and buttons people use, including clicks on our booking buttons and help form sends. When you arrive from one of our Google ads, the <strong>Google Ads</strong> part of the same Google tag keeps the ad click ID so we can see whether the ad led to a booked call. We turn ad personalization off, so your visit is not used for remarketing or ad audiences.</p>
<p>The site is hosted by <strong>GitHub Pages</strong>. Like any web host, GitHub receives your IP address and browser details when you load a page, and may keep them in its logs for security.</p>
<p>Fonts and images load from our own site. We don't use Google Fonts or other font services.</p>

<h3>When you contact us</h3>
<p>Our help form and our theme support form ask for your name, email, store address and message, and the support form lets you attach files. The form sends this to our email, which runs on <strong>Google Workspace</strong>, through a Google Apps Script. Emails you send us are kept there too. We use what you send to answer you and to fix what's broken.</p>

<h3>When you sign up for email</h3>
<p>If you give us your email for our newsletter or our free audit prompts on the Services page, it goes through a small <strong>Cloudflare</strong> service to <strong>beehiiv</strong>, the platform that sends our newsletter. We use it to send you the newsletter. Every email has an unsubscribe link.</p>

<h3>When you book a call</h3>
<p>Booking links open a <strong>Google Calendar</strong> booking page. Google collects the name and email you enter there and shares them with us so we can meet.</p>

<h2 id="cookies">Cookies</h2>
<p><strong>Your choice.</strong> If your device's time zone is in Europe, including the UK and Switzerland, Clarity only loads after you click Accept on the cookie banner. Everyone else gets Clarity unless they turn it off. Anyone can change their choice with <a href="/privacy/#cookies" data-cookie-choice>Cookie choices</a>, also in the footer of every page. We keep your choice in your browser, not on our servers. We tell Clarity not to use its advertising storage.</p>
<p>Google Analytics sets cookies that start with <code>_ga</code> to count visits and tell returning browsers apart; Google lists them in its <a href="https://support.google.com/analytics/answer/11397207" rel="noopener">Analytics cookie list</a>. When you come from one of our Google ads, Google also sets cookies that start with <code>_gcl</code> to remember the ad click. Microsoft Clarity sets cookies on this site, including <code>_clck</code> and <code>_clsk</code>, and Microsoft may set its own cookies such as <code>MUID</code>, <code>CLID</code>, <code>ANONCHK</code>, <code>SM</code> and <code>MR</code>. They let Clarity group the pages of one visit and recognize a returning browser. Microsoft lists them in its <a href="https://learn.microsoft.com/en-us/clarity/setup-and-installation/clarity-cookies" rel="noopener">Clarity cookie list</a>.</p>
<p>You can block or delete cookies in your browser settings. The site works without them.</p>

<h2>How we use it</h2>
<ul>
<li>To answer your questions and give support.</li>
<li>To send email you signed up for.</li>
<li>To understand which pages help and which confuse, and fix them.</li>
<li>To keep the site and our services secure, and to meet legal duties.</li>
</ul>

<h2>Who we share it with</h2>
<p>Only the services named above, which process it for us: Microsoft (Clarity), GitHub (hosting), Google (Workspace, Apps Script and Calendar), Cloudflare and beehiiv. We also share information if the law requires it, or with a buyer if the business is sold, under this policy.</p>
<p>We do not sell your personal information, and we do not share it for advertising.</p>

<h2>How long we keep it</h2>
<p>Messages and support conversations: as long as we need them to help you and to keep normal business records. Newsletter sign-ups: until you unsubscribe. Clarity data: as long as Microsoft keeps it under its own settings for Clarity.</p>

<h2>Your choices and rights</h2>
<p>You can ask us what we hold about you, ask us to correct it, or ask us to delete it. Email <a href="mailto:support@convertcpg.com">support@convertcpg.com</a> and we will answer within 30 days. If a privacy law where you live gives you more rights, we will honor them. You can unsubscribe from our emails at any time.</p>

<h2>Children</h2>
<p>This site is for businesses. It is not meant for anyone under 18, and we don't knowingly collect information from them.</p>

<h2>Security</h2>
<p>The site is served over HTTPS, and we limit who can see what you send us. No method is perfectly secure, so please don't send passwords or payment details by email or form.</p>

<h2>Changes</h2>
<p>If we change this policy, we will update it here and change the date at the top.</p>

<h2>Contact</h2>
<p>The Mendolia Group Corp, doing business as ConvertCPG, West Islip, New York, USA. <a href="mailto:support@convertcpg.com">support@convertcpg.com</a></p>
"""

TERMS = f"""
<p class="updated">Last updated {UPDATED}</p>
<div class="summary"><ul>
<li>These terms cover convertcpg.com and our Shopify apps. Shopify's own terms apply too.</li>
<li>Shopify bills app plans. Cancel any time by changing plan or uninstalling.</li>
<li>Your store data stays yours. You are responsible for what you upload.</li>
<li>We work hard to keep the apps running, but they come without warranties, and our liability is limited.</li>
</ul></div>

<h2>Who we are</h2>
<p>ConvertCPG is a trade name of The Mendolia Group Corp, based in West Islip, New York, USA (“we”, “us”). By using convertcpg.com or one of our Shopify apps, you agree to these terms. If you use them for a business, you agree for that business.</p>

<h2>Our Shopify apps</h2>
<h3>Installing and Shopify's terms</h3>
<p>You install our apps through the Shopify App Store. Your use of Shopify, including how Shopify bills you, is covered by Shopify's own terms. If these terms and Shopify's terms conflict on billing or the App Store, Shopify's terms win.</p>
<h3>Plans and billing</h3>
<p>Paid plans are billed by Shopify, in US dollars, every 30 days or yearly if you choose a yearly plan. Paid plans start with a free trial when the listing says so. You can change plans or cancel any time by changing your plan in the app or uninstalling it. Except where the law requires otherwise, charges already made are not refunded, and you won't be charged again after you cancel. We may change prices with notice through Shopify, and changes take effect at your next billing period.</p>
<h3>Your data</h3>
<p>The retailers, stores and settings you add are yours. You give us permission to store and process them only to run the app for you. You are responsible for having the right to upload what you upload, and for keeping store details accurate. How we handle data is in the app's <a href="/apps/where-to-buy/privacy/">privacy policy</a>.</p>
<h3>Acceptable use</h3>
<p>Don't use our apps to break the law, upload content you don't have rights to, harm other people, try to get around plan limits or security, or overload or reverse engineer the service.</p>
<h3>Other services</h3>
<p>Our apps rely on other providers, such as map tiles and address lookup. They may change or have outages that are outside our control.</p>
<h3>Changes and availability</h3>
<p>We improve the apps often and may add, change or remove features. We aim to keep them running all the time, but we don't promise they will be free of interruptions or errors.</p>

<h2>Our theme</h2>
<p>Conviction will be sold only through the Shopify Theme Store. When it is, your purchase and license are covered by Shopify's Theme Store terms. These terms cover the support we give for it.</p>

<h2>Our services</h2>
<p>Setup and conversion projects are covered by the written proposal or agreement for that project. If it conflicts with these terms, the project agreement wins.</p>

<h2>Our website</h2>
<p>The articles, guides and data on this site are general information, not professional advice for your business. You may share and quote short parts with a link back. Don't copy the site or misuse it, for example by scraping it at a rate that slows it down.</p>

<h2>Ours and yours</h2>
<p>We own our apps, theme, website, content and brand. Using them doesn't give you ownership of any of it. If you send us feedback or ideas, we may use them without owing you anything.</p>

<h2>No warranties</h2>
<p>Our apps, theme and website are provided “as is” and “as available”, without warranties of any kind, including fitness for a particular purpose, to the extent the law allows.</p>

<h2>Limits on liability</h2>
<p>To the extent the law allows, we are not liable for indirect, incidental, special or consequential losses, or for lost profits, revenue or data. Our total liability for any claim is limited to the greater of what you paid us in the 12 months before the claim, or 100 US dollars.</p>

<h2>Your responsibility</h2>
<p>If a claim against us comes from content you uploaded or from your breaking these terms, you agree to cover our reasonable costs from it.</p>

<h2>Ending</h2>
<p>You can stop using our apps at any time by uninstalling them. We may suspend or end access if these terms are broken, or if we stop offering an app, with notice where we can.</p>

<h2>Law</h2>
<p>These terms are governed by the laws of the State of New York, USA. Any dispute goes to the state or federal courts in New York.</p>

<h2>Changes</h2>
<p>We may update these terms. We will post the new version here and change the date at the top. If you keep using our apps or site after that, the new terms apply.</p>

<h2>Contact</h2>
<p>The Mendolia Group Corp, doing business as ConvertCPG, West Islip, New York, USA. <a href="mailto:support@convertcpg.com">support@convertcpg.com</a></p>
"""


def legal(write, path, title, h1, lead, content, desc):
    body = f"""{header(None)}
<main id="content">
<section class="support-hero">
<div class="eyebrow">ConvertCPG</div>
<h1 class="display">{h1}</h1>
<p class="lead">{lead}</p>
</section>
<section class="section"><article class="prose legal">{content}</article></section>
</main>
"""
    write(path + "index.html", head(title, desc, "/" + path, extra=PAGE_CSS) + body + tail())


# ---------------------------------------------------------------- 404 and the /apps/ redirect
def not_found(write):
    page = head("Page not found · ConvertCPG", "This page isn't here.", "/404.html", extra=PAGE_CSS)
    page = page.replace('<link rel="canonical" href="https://convertcpg.com/404.html">\n', "")
    page = page.replace('<meta property="og:url" content="https://convertcpg.com/404.html">\n', "")
    page = page.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    body = f"""{header(None)}
<main id="content">
<section class="nf">
<div class="eyebrow">404</div>
<h1 class="display">That page isn't here.</h1>
<p class="lead">It may have moved, or the link had a typo. One of these should get you where you were going.</p>
<ul>
<li><a class="button" href="/">Home</a></li>
<li><a class="button button--ghost" href="/apps/where-to-buy/">Store Locator</a></li>
<li><a class="button button--ghost" href="/apps/where-to-buy/docs/">Docs</a></li>
<li><a class="button button--ghost" href="/blog/">Blog</a></li>
<li><a class="button button--ghost" href="/#help">Contact</a></li>
</ul>
</section>
</main>
"""
    write("404.html", page + body + tail())


def apps_redirect(write):
    write("apps/index.html", """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ConvertCPG Store Locator · ConvertCPG</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://convertcpg.com/apps/where-to-buy/">
<meta http-equiv="refresh" content="0; url=/apps/where-to-buy/">
<script>location.replace("/apps/where-to-buy/");</script>
</head>
<body><p><a href="/apps/where-to-buy/">ConvertCPG Store Locator</a></p></body>
</html>
""")


def build(home_css, write):
    app_page(home_css, write)
    whats_new(write)
    legal(write, "privacy/", "Privacy policy · ConvertCPG", "Privacy policy.",
          "What convertcpg.com collects, why, and what you can ask us to do with it.", PRIVACY,
          "How convertcpg.com collects and uses information: Microsoft Clarity, contact forms, email sign-ups, and your rights.")
    legal(write, "terms/", "Terms of service · ConvertCPG", "Terms of service.",
          "The rules for using convertcpg.com and our Shopify apps.", TERMS,
          "Terms for using convertcpg.com and ConvertCPG's Shopify apps: plans and billing through Shopify, your data, warranties and liability.")
    not_found(write)
    apps_redirect(write)
