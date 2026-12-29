#!/usr/bin/env python3
"""Build the ConvertCPG site pages: home, about, FAQ, services.
Also refreshes the shared header and footer on the support page.

Usage: python3 tools/build-site.py
Docs page: python3 tools/build-docs.py <conviction-theme-docs.md>
"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_layout import head, header, tail, FOOTER, LISTING, add_clarity, pic, refresh_page, tag_listing, CLARITY  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
IMG = "/assets/conviction/img/"
SOON = '<span class="button button--soon" aria-disabled="true">Coming soon to the Shopify Theme Store</span>'


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(tag_listing(text, path))
    print("Wrote", path)


# ---------------------------------------------------------------- HOME
RAIL_STEPS = [
    ("Story chapter", "The opening claim", "Why we built Sowfield.",
     "Six bottles on the counter and no idea what was in them. So we made one scoop with every dose printed.",
     "One scoop, every morning.", "Daily Foundation · $64", "Add to cart", "story-chapter.jpg"),
    ("Ingredients", "Proof, with doses and sources", "Every ingredient, with its dose.",
     "Nothing hidden behind a proprietary blend. Each card shows the amount and why it is there.",
     "Every dose on the label.", "Daily Foundation · $64", "Add to cart", "ingredients.jpg"),
    ("Stats", "Numbers with sources", "Every batch, tested.",
     "Large numbers with a source line under each, so the claim and the proof sit together.",
     "Tested batch by batch.", "Certificates on every batch page", "Add to cart", "batch-testing.jpg"),
    ("Reverse risk", "Removes the last doubt", "Try it for 60 days.",
     "Your guarantee, returns and shipping promises in one place, right before the decision.",
     "Love it or your money back.", "Pause or cancel any time", "Subscribe and save", "morning-glass.jpg"),
]
MODULES = [
    ("Story chapter", "One moment of the story, with image and link."),
    ("Story sequence", "Numbered steps, or pinned on scroll."),
    ("Ingredients", "Name, role, amount, benefit and source."),
    ("Difference", "“The usual way” next to “Our way”."),
    ("Why grid", "Icon, heading and text in 2 to 4 columns."),
    ("Why for you", "“If you’re… then this is for you.”"),
    ("Stats", "Large numbers with labels and sources."),
    ("Testimonial", "A review carousel with ratings."),
    ("Press", "Press logos with short quotes."),
    ("Customer photos", "A lightbox grid with “Shop the look”."),
    ("Comparison table", "You against up to 3 competitors."),
    ("FAQ", "Filterable accordions, with a jump to buy."),
    ("Reverse risk", "Guarantee, returns and shipping promises."),
    ("Founder note", "Portrait, letter, video and signature."),
    ("Manifesto", "One large statement, plain or dark."),
]
DIFF = [
    ("Product page", "Gallery, price, button, and a description nobody opens.", "A story that runs claim, proof, objection, offer."),
    ("Sticky cart", "Says “Add to cart” forever, whatever the shopper is reading.", "The Rail changes its message to match the section on screen."),
    ("Bundles", "Another app, another monthly bill, another script.", "Native bundle tiers with real savings and per-unit prices."),
    ("Proof", "Trust badges pasted at the bottom of the page.", "Stats, sources and reviews placed next to the claim they back."),
    ("Urgency", "Countdown timers and “12 people are viewing this.”", "None. Persuasion by the product’s real story."),
]


def conviction_page():
    e = html.escape
    steps = []
    for i, (sec, hint, hl, body, rail, sup, btn, _img) in enumerate(RAIL_STEPS):
        steps.append(
            f'<li><button type="button" data-rail-step aria-pressed="{"true" if i == 1 else "false"}" '
            f'data-section="{e(sec)}" data-headline="{e(hl)}" data-body="{e(body)}" data-rail-text="{e(rail)}" '
            f'data-support="{e(sup)}" data-button="{e(btn)}"><span class="n">0{i+1}</span>'
            f'<span class="t"><b>{e(sec)}</b><span>{e(hint)}</span></span><span class="on" aria-hidden="true">On screen</span></button></li>')
    imgs = "".join(f'<img src="{IMG}{s[7]}" alt="" loading="lazy" class="{"is-on" if i == 1 else ""}">' for i, s in enumerate(RAIL_STEPS))
    cur = RAIL_STEPS[1]
    mods = "".join(f'<div class="module"><small>{i+1:02d}</small><b>{e(n)}</b><span>{e(w)}</span></div>' for i, (n, w) in enumerate(MODULES))
    diff = ['<div class="head" aria-hidden="true"></div><div class="head">A typical theme</div><div class="head us">Conviction</div>']
    for k, a, b in DIFF:
        diff.append(f'<div class="k">{e(k)}</div><div>{e(a)}</div><div class="us">{e(b)}</div>')
    body = f"""<div class="announce">Conviction is coming to the Shopify Theme Store. <a href="/conviction/docs/">Read the docs</a></div>
{header('conviction')}
<main id="content">
<section class="hero" data-rail-hide>
<div class="hero__copy">
<div class="kicker">Conviction · A Shopify theme</div>
<h1>The product page that makes the case.</h1>
<p class="lead">Conviction turns your product page into a story, section by section. Its Rail keeps Add to cart on screen and changes the message as shoppers read.</p>
<div class="buttons">{SOON}<a class="button button--ghost" href="#rail">Watch the Rail work</a></div>
<div class="hero__micro"><span>One-time purchase on the Shopify Theme Store</span><span>Free updates</span><span>Support from the founder</span></div>
</div>
<div class="mock" aria-label="Example product page built with Conviction" role="img">
<div class="mock__bar"><i></i><i></i><i></i><span class="mock__url">sowfield-wellness.myshopify.com/products/daily-foundation</span></div>
<div class="mock__body">
<img src="{IMG}daily-foundation.jpg" alt="" width="967" height="1200">
<div class="mock__info">
<div class="mock__brand">Sowfield</div>
<div class="mock__title">Daily Foundation</div>
<div>One scoop every morning. Every dose on the label.</div>
<div class="mock__price">$64 <small>$2.13 per serving</small></div>
<div style="font-size:11px;color:#6B6B68">Flavor: Unflavored</div>
<div class="chips"><span class="chip chip--on">Unflavored</span><span class="chip">Citrus</span><span class="chip">Cacao</span></div>
<div class="mock__atc">Add to cart</div>
</div>
</div>
<div class="rail-demo"><div><strong>One scoop replaces six bottles.</strong><span>Reading: The difference</span></div><em>Add to cart · $64</em></div>
<div class="mock__tag">The Rail: its message follows the story</div>
</div>
</section>

<section class="strip" aria-label="Conviction in numbers" data-rail="Fifteen story sections. Zero apps needed." data-rail-sub="Built into the theme">
<div><b>15</b><span>story sections built for product pages</span></div>
<div><b>0</b><span>apps needed for the Rail, bundle tiers or stories</span></div>
<div><b>92+</b><span>mobile Lighthouse performance on both demo product pages</span></div>
<div><b>10 yrs</b><span>of Shopify conversion work behind every section</span></div>
</section>

<section class="section manifesto" data-rail="Your page has to sell the product." data-rail-sub="Not just look good">
<div class="rule" aria-hidden="true"></div>
<h2 class="h2">Most themes sell the look. Your product page has to sell the product.</h2>
<p>A gallery, a price and a button can't explain why yours is worth it. Conviction gives every product page room to make the argument: what it is, why it's different, the proof, and the answer to every doubt.</p>
</section>

<section class="section" style="padding-top:0" aria-label="Conviction compared with a typical theme" data-rail="Claim, proof, objection, offer." data-rail-sub="The difference">
<div class="diff">{''.join(diff)}</div>
</section>

<section class="section section--ink" id="rail" data-rail="You're looking at one right now." data-rail-sub="This bar is a Conviction Rail">
<div class="rail-section">
<div>
<div class="kicker">The Adaptive Conviction Rail</div>
<h2 class="h2" style="margin-top:22px">A buy button that knows what they just read.</h2>
<p class="lead" style="margin-top:22px">The Rail appears once the buy box scrolls away. As each story section crosses the screen, its message changes to match. Its button adds the exact variant, quantity and plan picked in the buy box. Tap a section to see it change.</p>
<ul class="rail-steps">{''.join(steps)}</ul>
</div>
<div class="phone" aria-live="polite">
<div class="phone__screen">
<div class="phone__img">{imgs}</div>
<div class="phone__copy"><small data-f="section">{e(cur[0])}</small><b data-f="headline">{e(cur[2])}</b><p data-f="body">{e(cur[3])}</p></div>
<div class="rail-demo"><div><strong data-f="rail">{e(cur[4])}</strong><span data-f="support">{e(cur[5])}</span></div><em data-f="button">{e(cur[6])}</em></div>
</div>
</div>
</div>
</section>

<section class="section" id="sections" data-rail="Fifteen ways to make the argument." data-rail-sub="Story sections">
<div class="section-head">
<div><div class="kicker">Story sections</div><h2 class="h2" style="margin-top:18px;max-width:760px">Fifteen ways to make the argument.</h2></div>
<p>Stack them inside a product story or use them on any page. Start from a Supplement or Tech story, then swap in your copy. Connect any field to a metafield and each product tells its own story.</p>
</div>
<div class="modules">{mods}</div>
</section>

<section class="section section--tint" id="demos" data-rail="Two presets. Two real stores." data-rail-sub="Conviction and Verity">
<div style="text-align:center;display:flex;flex-direction:column;align-items:center;gap:18px;margin-bottom:48px">
<div class="kicker kicker--plain">Two presets, two demo stores</div>
<h2 class="h2">See it on a real store.</h2>
<p class="lead" style="margin:0 auto">Every preset installs exactly like its demo. The live demos open when Conviction launches.</p>
</div>
<div class="demos">
<article class="demo">
<img src="{IMG}northform-hero.jpg" alt="Northform demo store: a graphite keyboard on a desk" loading="lazy" style="object-position:50% 72%">
<div class="demo__body">
<div class="demo__top"><h3 class="sans">Conviction</h3><span class="tag">Electronics</span></div>
<p>Graphite, steel and clean sans-serif headings. Built for devices, hardware and technical products. Demo store: Northform.</p>
<span class="button button--soon" aria-disabled="true">Demo coming soon</span>
</div>
</article>
<article class="demo">
<img src="{IMG}sowfield-hero.jpg" alt="Sowfield demo store: a Daily Foundation canister and a green drink on a kitchen counter" loading="lazy">
<div class="demo__body">
<div class="demo__top"><h3>Verity</h3><span class="tag">Wellness</span></div>
<p>Warm sand, moss and editorial serif headings. Built for supplements, wellness and ingredient-led products. Demo store: Sowfield.</p>
<span class="button button--soon" aria-disabled="true">Demo coming soon</span>
</div>
</article>
</div>
</section>

<section class="section" data-rail="Built and shot like real brands." data-rail-sub="The demo stores">
<div class="section-head">
<h2 class="h2" style="max-width:760px">Two brands, built and shot like real ones.</h2>
<p>Every product, photo and story section on the demos is set up the way a merchant would do it, in the theme editor.</p>
</div>
<div class="mosaic">
<img class="tall" src="{IMG}sowfield-counter.jpg" alt="Sowfield canister on a kitchen counter" loading="lazy">
<img src="{IMG}northform-typing.jpg" alt="Typing on a Northform keyboard" loading="lazy">
<img src="{IMG}sowfield-set.jpg" alt="Sowfield canister and tin together" loading="lazy">
<img class="wide" src="{IMG}northform-desk.jpg" alt="A Northform desk setup from above" loading="lazy">
</div>
</section>

<section class="section" style="padding-top:0" data-rail="The selling features, built in." data-rail-sub="No extra apps">
<div class="included">
<div style="display:flex;flex-direction:column;gap:20px">
<div class="kicker">Everything included</div>
<h2 class="h2">The selling features, built in.</h2>
<p class="lead">No extra apps for the things every product page needs. Fewer scripts, fewer monthly bills.</p>
</div>
<div class="included__cols">
<div><h3>Selling</h3><ul><li>Bundle tiers with savings</li><li>Subscriptions via selling plans</li><li>Color and image swatches</li><li>Unit pricing</li><li>Shop Pay Installments</li><li>Accelerated checkout</li><li>Gift cards with recipient</li><li>Local pickup</li></ul></div>
<div><h3>Store</h3><ul><li>Cart drawer or cart page</li><li>Free shipping progress bar</li><li>Predictive search</li><li>Collection filters</li><li>Quick buy and image zoom</li><li>Mega menu</li><li>Editorial blog layouts</li><li>Newsletter and contact</li></ul></div>
<div><h3>Control</h3><ul><li>App blocks on product pages</li><li>Custom Liquid everywhere</li><li>Metafield-driven stories</li><li>Shopify font library</li><li>French, German, Spanish, Italian</li><li>Keyboard and screen reader tested</li><li>Reduced motion respected</li><li>Free updates</li></ul></div>
</div>
</div>
</section>

<section class="fit" aria-label="Who Conviction is for" data-rail="Built for products worth explaining." data-rail-sub="Is it right for you?">
<div><h3>Conviction is for you if</h3><ul><li>Your product needs explaining before people buy it</li><li>You sell a hero product or a small, focused catalog</li><li>You run paid traffic to product pages</li><li>You'd rather earn trust than fake urgency</li></ul></div>
<div class="muted"><h3>Probably not if</h3><ul><li>You sell thousands of SKUs and shoppers mostly browse</li><li>You want a marketplace feel</li><li>Your products sell on the photo alone</li></ul></div>
</section>

<section class="section" data-rail="Support comes from the person who built it." data-rail-sub="A note from the founder">
<div class="founder">
<img src="{IMG}biagio-portrait.jpg" alt="Biagio Mendolia, founder of ConvertCPG" width="960" height="1200" loading="lazy">
<div class="founder__copy">
<div class="kicker">A note from the founder</div>
<blockquote>“I spent ten years rebuilding product pages by hand for Shopify brands. Conviction is that page, built into a theme.”</blockquote>
<p>I've built Shopify stores since I was 16, worked on hundreds of brands, and built and sold my own. The pages that sold told a story and kept the buy button close. Now that's the default. When you email support, you get me.</p>
<div class="founder__foot"><div class="sig">Biagio<small>Biagio Mendolia, founder of ConvertCPG</small></div><a href="/about/">Read the full story →</a></div>
</div>
</div>
</section>

<section class="section" style="padding-top:0" data-rail="Docs, support and updates in the open." data-rail-sub="After you buy">
<div class="promise">
<a class="dark" href="/conviction/support/"><h3>Answered by the builder</h3><p>No ticket queue. The person who wrote the code reads your request, within 2 business days.</p><span class="go">Contact support →</span></a>
<a href="/conviction/docs/"><h3>Docs for every setting</h3><p>Every section, block and setting explained in plain language, with a troubleshooting FAQ.</p><span class="go">Read the docs →</span></a>
<a href="/conviction/docs/#version-history"><h3>Updated in the open</h3><p>Free updates. Every release is dated and listed with what changed.</p><span class="go">See the changelog →</span></a>
</div>
</section>

<section class="section" style="padding-top:0" data-rail="Questions before you buy?" data-rail-sub="Straight answers">
<div class="mini-faq">
<div style="display:flex;flex-direction:column;gap:20px"><h2 class="h2">Before you buy.</h2><a href="/conviction/faq/">All questions →</a></div>
<dl>
<dt>When can I buy Conviction?</dt><dd>Conviction is in development for the Shopify Theme Store. Once it's approved, it will be sold there and only there.</dd>
<dt>Will I be able to try it first?</dt><dd>Yes. Shopify lets you add a Theme Store theme to your store and customize it with your own products for free. You pay when you publish.</dd>
<dt>Is it a one-time payment?</dt><dd>Yes. One payment on the Shopify Theme Store, with free updates.</dd>
<dt>Does it work with my apps?</dt><dd>Reviews and bundle apps plug in with app blocks. Shopify Subscriptions, Recharge, Skio, Smartrr and other selling plan apps show in the buy box on their own.</dd>
</dl>
</div>
</section>

<section class="final" data-rail="Coming soon to the Shopify Theme Store." data-rail-sub="Conviction">
<h2>Let your product page make the case.</h2>
<p>Conviction is in development for the Shopify Theme Store.</p>
<div class="buttons" style="justify-content:center"><span class="button button--soon-dark" aria-disabled="true">Coming soon to the Shopify Theme Store</span><a class="button button--light" href="/conviction/docs/">Read the docs</a></div>
</section>
</main>

<div class="site-rail" role="complementary" aria-label="Conviction Rail" aria-hidden="true" inert>
<div><b>You're looking at a Conviction Rail.</b><span>This site runs its own</span></div>
<a href="/conviction/docs/">Read the docs</a>
</div>
"""
    jsonld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","@id":"https://convertcpg.com/#org","name":"ConvertCPG",'
              '"legalName":"The Mendolia Group Corp","url":"https://convertcpg.com/","logo":"https://convertcpg.com/assets/brand/convertcpg-mark-512.png",'
              '"email":"support@convertcpg.com","founder":{"@type":"Person","@id":"https://convertcpg.com/about/#person","name":"Biagio Mendolia"}}</script>\n')
    write("conviction/index.html", head("Conviction · A Shopify theme by ConvertCPG",
                                        "Conviction is a Shopify theme for brands that teach and sell on the same page. Story sections and the Adaptive Conviction Rail. Coming soon to the Shopify Theme Store.",
                                        "/conviction/", extra=jsonld) + body + tail())


# ---------------------------------------------------------------- HOME (company page, app first; 2026-12-01)
APP_IMG = "/assets/apps/locator/"
FORM_ENDPOINT = "https://script.google.com/macros/s/AKfycbyFqsEktudF5mVP9ejOATatsoR8jIpyc_XU69UpLYkAUVA4H9FTzPpFqZKhz1RdTMSsAg/exec"
# value, label, product the request is about (the backend's emails follow it)
TOPICS = [
    ("question", "Question about the app", "ConvertCPG Store Locator"),
    ("setup", "Help setting up the app", "ConvertCPG Store Locator"),
    ("demo", "Free demo for my brand", "ConvertCPG Store Locator"),
    ("audit", "Conversion audit of my store", "ConvertCPG"),
    ("next", "News on the next app", "ConvertCPG"),
    ("other", "Something else", "ConvertCPG"),
]
APP_STEPS = [
    ("Add your stores", "Add them one by one or upload a spreadsheet. Each store is placed on the map for you. No map account or API key.", "admin-home.jpg",
     "The app's home page in the Shopify admin: the setup guide with all five steps done, and 307 stores across 8 retailers"),
    ("Pick what each retailer sells", "Tick the products each retailer carries once. Every store of that retailer follows, so shoppers only see stores that stock what they want.", "admin-products.jpg",
     "The Products page in the app: products in rows, retailers in columns, with a tick where a retailer sells the product"),
    ("Show it on your store", "A store finder on your Where to buy page and “Find it at” on your product pages, added from your theme editor. No code.", "find-it-at.jpg",
     "A product page with “Find it in stores at” listing five retailers and a “Find a store near me” button"),
    ("Make it look like your store", "Pick the map style and the colour of your store markers in the app. Changes show on your store as soon as you save.", "customize.jpg",
     "The Customize page in the app: a colour map of Austin with numbered markers, map style options and the store marker colour"),
]

HOME_CSS = """<style>
.home-hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:center;padding:72px var(--gutter,32px) 64px;max-width:1280px;margin:0 auto}
.home-hero h1{margin:0;font-family:var(--serif);font-weight:400;font-size:clamp(40px,4.4vw,64px);line-height:1.02;letter-spacing:-.018em}
.home-hero .lead{margin:22px 0 0}
.home-hero .buttons{margin-top:30px}
.home-hero__micro{display:flex;flex-wrap:wrap;gap:8px 20px;margin-top:22px;font-size:14px;color:var(--muted)}
.home-hero__micro span::before{content:"✓ ";color:var(--sand-text)}
.shot{margin:0;border-radius:16px;overflow:hidden;border:1px solid var(--line);box-shadow:0 24px 60px -28px rgba(20,20,18,.35);background:var(--paper)}
.shot img{display:block;width:100%;height:auto}
.app-steps{display:grid;gap:72px}
.app-step{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:56px;align-items:center}
.app-step:nth-child(even){grid-template-columns:minmax(0,7fr) minmax(0,4fr)}
.app-step:nth-child(even) .app-step__copy{order:2}
.app-step small{font-family:var(--serif);font-size:22px;color:#7F6139}
.app-step h3{margin:8px 0 12px;font-family:var(--serif);font-weight:400;font-size:clamp(28px,3vw,40px);line-height:1.1}
.app-step p{margin:0;font-size:17px;line-height:1.65;color:var(--text-2)}
.help{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:56px;align-items:start}
.help__side p{margin:0 0 14px;font-size:16px;line-height:1.65;color:var(--text-2)}
.help-form{display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:32px;border:1px solid var(--line);border-radius:18px;background:var(--paper)}
.help-form .field{display:flex;flex-direction:column;gap:8px;font-size:14px;font-weight:500}
.help-form .field--full{grid-column:1/-1}
.help-form select{width:100%;min-height:50px;padding:12px 14px;border:1px solid var(--line);border-radius:10px;background:var(--paper);font:inherit;font-size:16px;color:inherit}
.help-form select:focus{outline:2px solid var(--ink);outline-offset:1px}
.help-form .field textarea{min-height:130px}
.help-form .hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.help-form button{justify-self:start}
.help-msg{grid-column:1/-1;margin:0;padding:14px 16px;border-radius:10px;font-size:15px;line-height:1.5}
.help-msg--err{background:#FBEAE7;color:#8A2A1B}
.help-thanks{padding:32px;border-radius:18px;background:var(--tint)}
.help-thanks h3{margin:0 0 10px;font-family:var(--serif);font-weight:400;font-size:30px}
.help-thanks p{margin:0;font-size:16px;line-height:1.6;color:var(--text-2)}
.founder-home{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:56px;align-items:center}
.founder-home .portrait{position:relative}
.founder-home .letter__body{display:flex;flex-direction:column;gap:16px;font-size:17px;line-height:1.7;color:var(--text-2)}
.founder-home h2{margin:0 0 6px}
.next{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.next article{display:flex;flex-direction:column;gap:12px;padding:32px;border:1px solid var(--line);border-radius:18px;background:var(--paper)}
.next small{font-size:13px;letter-spacing:.04em;text-transform:uppercase;color:var(--sand-text)}
.next h3{margin:0;font-family:var(--serif);font-weight:400;font-size:30px}
.next p{margin:0;font-size:16px;line-height:1.65;color:var(--text-2)}
.next a{margin-top:auto;font-weight:500}
.svc-mini{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:56px;align-items:start}
.svc-mini .process{grid-template-columns:1fr 1fr}
.svc-mini .process>div{padding-bottom:28px}
.svc-mini .process>div:nth-child(odd){border-left:0;padding-left:0}
@media (max-width:900px){
.home-hero,.app-step,.app-step:nth-child(even),.help,.founder-home,.svc-mini,.next{grid-template-columns:minmax(0,1fr);gap:32px}
.home-hero{padding:40px 16px 40px}
.app-step:nth-child(even) .app-step__copy{order:0}
.app-steps{gap:56px}
.help-form{grid-template-columns:minmax(0,1fr);padding:22px}
.help-form button{justify-self:stretch}
.home-hero .buttons .button{width:100%}
.founder-home .portrait img{max-width:360px}
.svc-mini .process{grid-template-columns:minmax(0,1fr)}
.svc-mini .process>div{border-left:0;padding-left:0}
}
</style>
"""

HOME_JS = """<script>
(function () {
  var form = document.getElementById('help-form');
  if (!form) return;
  var err = document.getElementById('help-error');
  var send = document.getElementById('help-send');
  var topic = form.elements.topic;
  function v(n) { return form.elements[n].value.trim(); }
  function showError(msg) { err.innerHTML = msg; err.hidden = false; }
  // Buttons elsewhere on the page that open the form on a topic ("Book a free demo").
  document.querySelectorAll('[data-topic-link]').forEach(function (a) {
    a.addEventListener('click', function () { topic.value = a.getAttribute('data-topic-link'); });
  });
  if (location.hash === '#demo') topic.value = 'demo';
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    err.hidden = true;
    var missing = ['name', 'email', 'store', 'message'].filter(function (n) { return !v(n); });
    if (missing.length) {
      showError('Please fill in: ' + missing.map(function (n) { return form.elements[n].getAttribute('data-label'); }).join(', ') + '.');
      form.elements[missing[0]].focus();
      return;
    }
    if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v('email'))) { showError('Please check your email address.'); form.elements.email.focus(); return; }
    if (form.elements.website.value) return;
    var opt = topic.options[topic.selectedIndex];
    send.disabled = true; send.textContent = 'Sending...';
    fetch(form.getAttribute('data-endpoint'), {
      method: 'POST',
      headers: { 'Content-Type': 'text/plain;charset=utf-8' },
      body: JSON.stringify({
        name: v('name'), email: v('email'), store: v('store'),
        theme: opt.getAttribute('data-product'), subject: opt.text,
        description: v('message'), presale: topic.value === 'demo' || topic.value === 'audit',
        files: [], page: location.href, website: form.elements.website.value
      })
    }).then(function (res) { return res.json(); }).then(function (data) {
      if (!data || !data.ok) throw new Error('failed');
      document.getElementById('help-thanks-email').textContent = v('email');
      form.hidden = true;
      var t = document.getElementById('help-thanks'); t.hidden = false; t.focus();
      if (window.gtag) window.gtag('event', 'generate_lead', { form: 'help', topic: topic.value });
    }).catch(function () {
      showError('Something went wrong sending your message. Please try again, or email <a href="mailto:support@convertcpg.com">support@convertcpg.com</a>.');
    }).then(function () { send.disabled = false; send.textContent = 'Send'; });
  });
})();
</script>
"""


def home():
    e = html.escape
    steps = "".join(f"""<div class="app-step">
<div class="app-step__copy"><small>0{i+1}</small><h3>{e(t)}</h3><p>{e(d)}</p></div>
<figure class="shot">{pic(APP_IMG + img[:-4], alt, 1600, 900, [800, 1200, 1600], "(max-width: 900px) calc(100vw - 32px), 700px")}</figure>
</div>""" for i, (t, d, img, alt) in enumerate(APP_STEPS))
    options = "".join(f'<option value="{v}" data-product="{e(p)}">{e(l)}</option>' for v, l, p in TOPICS)
    body = f"""{header('home')}
<main id="content">
<section class="home-hero" id="app">
<div>
<div class="app-lockup"><img src="{APP_IMG}icon.png" alt="" width="56" height="56"><div><strong>ConvertCPG Store Locator</strong><span>New on the Shopify App Store</span></div></div>
<h1>Show shoppers where to buy you in stores.</h1>
<p class="lead">ConvertCPG Store Locator is a store finder for brands sold in grocery, pharmacy and specialty retail. Shoppers search by ZIP code, city or their location and see the nearest stores that carry the product they want.</p>
<div class="buttons"><a class="button" href="{LISTING}">Install on Shopify</a><a class="button button--ghost" href="#help" data-topic-link="demo">Book a free demo</a></div>
<div class="home-hero__micro"><span>Free plan</span><span>No map account or API key</span><span>US, Canada and Mexico</span></div>
</div>
<figure class="shot">{pic(APP_IMG + "finder", "A Where to buy page: search for ZIP 78701 with a list of nearby stores and their retailers next to a map with numbered pins", 1600, 900, [800, 1200, 1600], "(max-width: 900px) calc(100vw - 32px), 620px", lazy=False, high=True)}</figure>
</section>

<section class="section section--tint">
<div class="section-head">
<h2 class="h2" style="max-width:640px">Live in five steps.</h2>
<p>A setup guide in the app walks you through them and ticks each one off once shoppers can see it.</p>
</div>
<div class="app-steps">{steps}</div>
<div class="buttons" style="margin-top:56px"><a class="button" href="{LISTING}">Install on Shopify</a><a class="button button--ghost" href="/apps/where-to-buy/">See everything it does</a></div>
</section>

<section class="section" id="help">
<div class="help">
<div class="help__side">
<div class="kicker kicker--plain" style="margin-bottom:16px">Need help?</div>
<h2 class="h2" style="margin:0 0 20px">Ask the person who built it.</h2>
<p>Questions about the app, help with setup, or a free demo for your brand. I read every message myself and reply within one business day.</p>
<p>Already installed? Chat with us from inside the app, or email <a href="mailto:support@convertcpg.com">support@convertcpg.com</a>.</p>
</div>
<div>
<form id="help-form" class="help-form" novalidate data-endpoint="{FORM_ENDPOINT}">
<label class="field field--full"><span>What do you need?</span><select name="topic">{options}</select></label>
<label class="field"><span>Name</span><input type="text" name="name" autocomplete="name" required data-label="Name"></label>
<label class="field"><span>Email</span><input type="email" name="email" autocomplete="email" required data-label="Email"></label>
<label class="field field--full"><span>Your store</span><input type="text" name="store" inputmode="url" required placeholder="yourbrand.com" data-label="Your store"></label>
<label class="field field--full"><span>Message</span><textarea name="message" required data-label="Message"></textarea></label>
<div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<p id="help-error" class="help-msg help-msg--err" role="alert" hidden></p>
<button class="button" type="submit" id="help-send">Send</button>
</form>
<div id="help-thanks" class="help-thanks" tabindex="-1" hidden><h3>Got it. Thank you.</h3><p>A copy is on its way to <span id="help-thanks-email"></span>. I reply within one business day, Monday to Friday.</p></div>
</div>
</div>
</section>

<section class="section section--tint">
<div class="founder-home">
<figure class="portrait" style="margin:0">
{pic(IMG + "biagio-portrait", "Biagio Mendolia", 960, 1200, [480, 960], "(max-width: 900px) 360px, 420px")}
<figcaption><strong>Biagio Mendolia</strong><br><span>Founder, ConvertCPG</span></figcaption>
</figure>
<div>
<div class="kicker kicker--plain" style="margin-bottom:16px">Who builds this</div>
<h2 class="h2">Hi, I'm Biagio.</h2>
<div class="letter__body">
<p>I built my first online store at 16. I've spent the ten years since building and fixing Shopify stores for other people's brands. Hundreds of them. Supplements, skincare, drinks, food. I built a DTC brand of my own and sold it.</p>
<p>ConvertCPG makes Shopify apps and themes for CPG brands. Each one is something I kept doing by hand for clients, built so you can have it without hiring me.</p>
<p>When you write in, you get me.</p>
<div class="sig" style="padding-top:4px">Biagio<small>Biagio Mendolia, founder</small></div>
<p style="margin-top:8px"><a href="/about/">More about me →</a></p>
</div>
</div>
</div>
</section>

<section class="section section--ink">
<div class="svc-mini">
<div>
<div class="kicker kicker--plain" style="color:var(--sand)">Done for you</div>
<h2 class="h2" style="margin:14px 0 20px">Want more of your visitors to buy?</h2>
<p style="margin:0 0 28px;font-size:17px;line-height:1.65;color:#D8D6D0">I also rebuild CPG stores for conversion. We find where your store loses sales, then restructure the pages that matter.</p>
<div class="buttons"><a class="button button--light" href="/services/">See services and results</a><a class="button button--outline-light" href="/services/#call">Book a 20-minute call</a></div>
</div>
<div class="process">
<div><b>01</b><h3>Audit</h3><p>Find exactly where your store loses conversions and revenue.</p></div>
<div><b>02</b><h3>Rebuild</h3><p>Restructure the store for the traffic you already pay for.</p></div>
<div><b>03</b><h3>Offers and bundles</h3><p>Offer stacking and bundle logic to lift order value.</p></div>
<div><b>04</b><h3>30-day check</h3><p>Review the data, tune further, lock in the result.</p></div>
</div>
</div>
</section>

<section class="section">
<div class="section-head"><h2 class="h2">Coming next.</h2><p>Two more ways to help a CPG product page sell.</p></div>
<div class="next">
<article><small>Shopify theme · In development</small><h3>Conviction</h3><p>A theme for brands that teach and sell on the same page. Story sections, and a buy bar that changes its message as shoppers read. Coming to the Shopify Theme Store.</p><a href="/conviction/">See Conviction →</a></article>
<article><small>Shopify app · In development</small><h3>A product page app for CPG</h3><p>Our second app, built to turn more product page visitors into buyers on any theme.</p><a href="#help" data-topic-link="next">Tell me when it launches →</a></article>
</div>
</section>

<section class="final">
<h2>Show shoppers where to buy you.</h2>
<p>Free plan available. A setup guide walks you through every step.</p>
<div class="buttons" style="justify-content:center"><a class="button button--light" href="{LISTING}">Install on Shopify</a><a class="button button--outline-light" href="#help" data-topic-link="demo">Book a free demo</a></div>
</section>
</main>
"""
    jsonld = ('<script type="application/ld+json">{"@context":"https://schema.org","@graph":['
              '{"@type":"Organization","@id":"https://convertcpg.com/#org","name":"ConvertCPG",'
              '"legalName":"The Mendolia Group Corp","url":"https://convertcpg.com/","logo":"https://convertcpg.com/assets/brand/convertcpg-mark-512.png",'
              '"email":"support@convertcpg.com","founder":{"@type":"Person","@id":"https://convertcpg.com/about/#person","name":"Biagio Mendolia"}},'
              '{"@type":"SoftwareApplication","name":"ConvertCPG Store Locator","applicationCategory":"BusinessApplication","operatingSystem":"Shopify",'
              '"url":"' + LISTING + '","publisher":{"@id":"https://convertcpg.com/#org"},'
              '"offers":{"@type":"Offer","price":"0","priceCurrency":"USD","description":"Free plan available"}}]}</script>\n')
    write("index.html", head("ConvertCPG · Shopify store locator for CPG brands",
                             "ConvertCPG Store Locator shows shoppers which stores carry your product, on a map, from your Shopify store. Free plan. Built by a Shopify operator for CPG brands.",
                             "/", og_image=APP_IMG + "finder.jpg", extra='<link rel="preload" as="image" href="' + APP_IMG + 'finder-800.webp" imagesrcset="' + APP_IMG + 'finder-800.webp 800w, ' + APP_IMG + 'finder-1200.webp 1200w, ' + APP_IMG + 'finder-1600.webp 1600w" imagesizes="(max-width: 900px) calc(100vw - 32px), 620px" fetchpriority="high">\n' + jsonld + HOME_CSS) + body + FOOTER + HOME_JS + "</body>\n</html>\n")


# ---------------------------------------------------------------- ABOUT (rewritten 2026-12-04: apps first)
def about():
    cases = [("A", "0.52%", "1.19%", "$27,727 to $47,019"), ("B", "1.4%", "4.31%", "$4,000 to $17,000"), ("C", "3.3%", "4.73%", "$84,150 to $138,924")]
    cs = "".join(f'<div class="case"><small>DTC brand on Shopify · {a}</small><div class="nums"><s>{b}</s><b>{c}</b></div><p>Conversion rate. Monthly revenue from {d}.</p></div>' for a, b, c, d in cases)
    body = f"""{header('about')}
<main id="content">
<section class="section about-hero">
<div style="display:flex;flex-direction:column;gap:26px">
<div class="kicker kicker--plain">About ConvertCPG</div>
<h1>I build the Shopify tools I kept making by hand.</h1>
<p class="lead">Ten years of building and fixing Shopify stores for other people's brands. ConvertCPG turns the fixes that worked into apps any brand can install.</p>
</div>
<figure class="portrait" style="margin:0">
{pic(IMG + "biagio-portrait", "Biagio Mendolia", 960, 1200, [480, 960], "(max-width: 900px) 90vw, 460px", lazy=False)}
<figcaption><strong>Biagio Mendolia</strong><br><span>Founder, ConvertCPG</span></figcaption>
</figure>
</section>

<section class="strip" aria-label="Background">
<div><b>10+</b><span>years in ecommerce, since age 16</span></div>
<div><b>100s</b><span>of Shopify brands worked on</span></div>
<div><b>3x</b><span>conversion rate on one client store, 1.4% to 4.31%</span></div>
<div><b>1</b><span>business day, the most you'll wait for a reply about the app</span></div>
</section>

<section class="section letter">
<div>
<div class="kicker kicker--plain" style="margin-bottom:16px">The founder note</div>
<blockquote>“Each app is something I kept doing by hand for clients.”</blockquote>
<div class="rule" aria-hidden="true"></div>
</div>
<div class="letter__body">
<p>I built my first online store at 16. I've been doing some version of this ever since.</p>
<p>I've spent ten years building and fixing Shopify stores for other people's brands. Hundreds of them. Supplements, skincare, drinks, gadgets, food. I built a DTC brand of my own and sold it.</p>
<p>ConvertCPG makes Shopify apps and themes for CPG brands. Each one is something I kept doing by hand for clients, built so you can have it without hiring me.</p>
<p>The first is <a href="/apps/where-to-buy/">ConvertCPG Store Locator</a>: a Where to buy page and “Find it at” on product pages, for brands sold in grocery, pharmacy and specialty retail. Next is an app for the product page itself, built to turn more visitors into buyers. And <a href="/conviction/">Conviction</a>, a theme for brands that teach and sell on the same page, is coming to the Shopify Theme Store.</p>
<p>I still take on a few <a href="/services/">conversion projects</a> for CPG brands. That work is where the apps come from.</p>
<p>When you email support, you get me. I'd rather hear what's broken than guess.</p>
<div class="sig" style="padding-top:8px">Biagio<small>Biagio Mendolia, founder</small></div>
</div>
</section>

<section class="section section--tint">
<div class="section-head">
<h2 class="h2" style="max-width:720px;font-size:clamp(32px,3.6vw,48px)">What the work did for clients.</h2>
<p style="font-size:14px;color:#6B6B68">Client results from my past work. Same brand, before and after a product page rebuild. Not results from our apps or theme.</p>
</div>
<div class="cases">{cs}</div>
</section>

<section class="section values">
<div><small>01</small><h3>Honest pages only</h3><p>No countdown timers. No fake stock counts. Nothing we make tricks a shopper into buying.</p></div>
<div><small>02</small><h3>Native, not bolted on</h3><p>Our app adds blocks you place in your theme editor. It never changes your theme's code.</p></div>
<div><small>03</small><h3>Small releases, often</h3><p>We watch how setup goes on real stores and fix what's confusing first. Every change is listed on <a href="/apps/where-to-buy/whats-new/">What's new</a>.</p></div>
</section>

<section class="cta-band">
<h2>Show shoppers where to buy you.</h2>
<div class="buttons"><a class="button button--light" href="/apps/where-to-buy/">See the Store Locator</a><a class="button button--outline-light" href="/#help">Ask me a question</a></div>
</section>
</main>
"""
    jsonld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","@id":"https://convertcpg.com/about/#person",'
              '"name":"Biagio Mendolia","jobTitle":"Founder, ConvertCPG","url":"https://convertcpg.com/about/",'
              '"image":"https://convertcpg.com' + IMG + 'biagio-portrait.jpg",'
              '"worksFor":{"@type":"Organization","@id":"https://convertcpg.com/#org","name":"ConvertCPG"},'
              '"knowsAbout":["Shopify","Shopify apps","Store locators","Conversion rate optimization","Ecommerce product pages","CPG brands"]}</script>\n')
    write("about/index.html", head("About Biagio Mendolia, founder of ConvertCPG",
                                   "ConvertCPG is Biagio Mendolia: ten years building Shopify stores for other brands, now making Shopify apps for CPG brands, starting with ConvertCPG Store Locator.",
                                   "/about/", og_image=IMG + "biagio-portrait.jpg", extra=jsonld) + body + tail())


# ---------------------------------------------------------------- FAQ
FAQS = [
    ("buying", "When can I buy Conviction?", "Conviction is in development for the Shopify Theme Store. Once it's approved, it will be sold there and only there. Shopify handles the payment and the license."),
    ("buying", "Will I be able to try it before I pay?", "Yes. Shopify lets you add a Theme Store theme to your store and customize it with your own products for free. You only pay when you publish it."),
    ("buying", "Is it a one-time payment?", "Yes. One payment on the Shopify Theme Store, no subscription. Updates are free for as long as you use the theme."),
    ("license", "Can I use it on more than one store?", "Each purchase covers one store. One license covers every market inside that store. For a second store, buy Conviction from that store."),
    ("license", "Can I move it to a new store?", "Shopify allows a transfer when both stores have the same owner and the old store is closed. Contact Shopify Support to start it."),
    ("updates", "How do updates work?", "New versions appear in your theme library. Updates that change settings install as a copy, so you can review before publishing. Every release is listed in the docs with what changed."),
    ("updates", "Will it slow my store down?", "Conviction has no app dependencies, and every release is tested with Lighthouse before it ships. Shopify also checks speed before listing any theme."),
    ("fit", "Is Conviction right for my store?", "It's built for brands with a product worth explaining: supplements, wellness, food and drink, beauty, devices. If you sell thousands of SKUs and shoppers mostly browse, a catalog-first theme will serve you better."),
    ("fit", "Do I need a developer?", "No. Everything is set in the theme editor. The docs walk through every section, and support answers setup questions."),
    ("fit", "Does it work with my apps?", "Reviews, bundles and other apps plug in with app blocks on the product page. Subscriptions from Shopify Subscriptions, Recharge, Skio, Smartrr and any app that uses selling plans show up in the buy box on their own."),
    ("fit", "Can I use my own fonts?", "Conviction uses Shopify’s font library, which works on every device and loads fast. Pick any font there in Theme settings."),
    ("support", "Who answers support?", "The person who built Conviction. We reply within 2 business days, Monday to Friday."),
    ("support", "Can you set it up or customize it for me?", "Yes, as a separate paid service from the same team. It is not part of the theme price."),
]


def faq():
    labels = [("all", "All questions"), ("buying", "Buying"), ("license", "Licensing"), ("updates", "Updates and speed"), ("fit", "Fit and apps"), ("support", "Support")]
    topics = "".join(f'<button type="button" data-topic="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in labels)
    items = "".join(f'<details data-topics="{t}"{" open" if i == 0 else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}'
                    + (' <a href="/services/">See setup and CRO services</a>.' if t == "support" and "customize" in q else "")
                    + '</p></details>' for i, (t, q, a) in enumerate(FAQS))
    body = f"""{header('faq')}
<main id="content">
<section class="support-hero">
<div class="eyebrow">Questions before you buy</div>
<h1 class="display">Straight answers.</h1>
<p class="lead">Buying, licensing, updates and what Conviction works with. Setup how-tos live in the <a href="/conviction/docs/">documentation</a>.</p>
</section>
<section class="section faq-page" style="padding-top:56px">
<div class="topics" role="group" aria-label="Filter by topic"><small>Filter by topic</small>{topics}</div>
<div class="faq faq--big">{items}</div>
</section>
<section class="cta-band" style="background:var(--tint);color:var(--ink)">
<div><h2 style="font-size:clamp(28px,3vw,40px)">Didn't see your question?</h2><p style="margin:8px 0 0;color:#3A3A38">Ask before you buy. The founder answers, within 2 business days.</p></div>
<a class="button" href="/conviction/support/">Ask a question</a>
</section>
</main>
"""
    jsonld = ('<script type="application/ld+json">' +
              '{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' +
              ",".join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' % (jstr(q), jstr(a)) for _, q, a in FAQS) +
              ']}</script>\n')
    write("conviction/faq/index.html", head("Conviction FAQ · ConvertCPG",
                                            "Straight answers about Conviction, the Shopify theme: buying, licensing, updates, apps and support.",
                                            "/conviction/faq/", extra=jsonld) + body + tail())


def jstr(s):
    import json
    return json.dumps(s)


# ---------------------------------------------------------------- SERVICES (rewritten 2026-12-08: Store Management leads)
CAL = "https://calendar.google.com/calendar/appointments/schedules/AcZssZ1MlwJUQRLryfM-Jmb5kQ7xuu3ASUg3G94ceDhWId4oDg8nM4r-BFE31bzVqb5iEkl2EhtcKrH4?gv=true"

SVC_CSS = """<style>
.svc-hero .lead{max-width:760px;margin:0 auto}
.svc-hero h1 span{display:block}
.svc-hero h1 .sand{color:var(--sand-text)}
.svc-hero__note{margin:0;font-size:15px;color:var(--text-2)}
.svc-hero__note b{font-weight:600;color:var(--ink)}
.sm-rows{display:flex;flex-direction:column;gap:14px}
.sm-row{display:grid;grid-template-columns:230px minmax(0,1fr);border:1px solid var(--line);border-radius:18px;background:var(--white);overflow:hidden}
.sm-row--first{border:1.5px solid var(--sand)}
.sm-row__label{padding:26px 24px;background:var(--tint);border-right:1px solid var(--line);display:flex;flex-direction:column;gap:6px;justify-content:center}
.sm-row__label h3{margin:0;font-family:var(--serif);font-weight:400;font-size:26px;line-height:1.15}
.sm-row__label span{font-size:14px;line-height:1.45;color:var(--text-2)}
.sm-row__label span b{display:block;font-weight:600;color:var(--sand-text)}
.sm-items{display:grid;grid-template-columns:repeat(var(--n,3),minmax(0,1fr))}
.sm-items>div{padding:24px 22px;border-left:1px solid var(--edge);font-size:15px;line-height:1.55;color:var(--text-2)}
.sm-items>div:first-child{border-left:0}
.sm-items b{display:block;margin-bottom:4px;font-size:16px;font-weight:600;color:var(--ink)}
.sm-expert{display:flex;gap:14px;align-items:flex-start}
.sm-expert img{width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:top;border:2px solid var(--sand);flex:none}
.sm-price{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:24px;align-items:stretch}
.sm-pricebox{padding:clamp(28px,3.4vw,44px);border-radius:18px;background:var(--ink);color:var(--paper);display:flex;flex-direction:column;gap:16px}
.sm-pricebox small{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--sand)}
.sm-pricebox .now{display:flex;align-items:baseline;flex-wrap:wrap;gap:6px 12px}
.sm-pricebox .now b{font-weight:700;font-size:clamp(64px,7vw,92px);line-height:.95;letter-spacing:-.03em;color:var(--sand);font-variant-numeric:tabular-nums}
.sm-pricebox .now span{font-size:17px;font-weight:500}
.sm-pricebox p{margin:0;font-size:16px;line-height:1.6;color:#D8D6D0}
.sm-pricebox p b{color:var(--paper);font-weight:600}
.sm-pricebox .rule{height:1px;background:#2E2E2B}
.sm-tags{display:flex;flex-wrap:wrap;gap:8px}
.sm-tags span{padding:6px 14px;border-radius:999px;background:var(--sand);color:var(--ink);font-size:13px;font-weight:600}
.sm-pricebox .button{align-self:flex-start;margin-top:6px}
.sm-value{padding:clamp(28px,3.4vw,44px);border:1.5px solid var(--sand);border-radius:18px;background:var(--white);display:flex;flex-direction:column;gap:18px}
.sm-value h3{margin:0;font-family:var(--serif);font-weight:400;font-size:clamp(24px,2.4vw,30px);line-height:1.15}
.sm-value table{width:100%;border-collapse:collapse;font-size:16px}
.sm-value td{padding:12px 0;border-bottom:1px solid var(--edge);color:var(--text-2);vertical-align:baseline}
.sm-value td:last-child{text-align:right;padding-left:12px;font-weight:500;color:var(--ink);font-variant-numeric:tabular-nums}
.sm-value tr.tot td{border-bottom:0;font-weight:600;color:var(--ink);padding-top:16px}
.sm-value tr.tot s{font-size:20px;color:var(--text-2);text-decoration-color:var(--sand-text);text-decoration-thickness:1.5px}
.sm-value p{margin:0;font-size:15px;line-height:1.6;color:var(--text-2)}
.sm-value p b{color:var(--ink);font-weight:600}
.sm-promise{margin-top:24px;padding:clamp(24px,3vw,36px);border:1.5px solid var(--sand);border-radius:18px;background:var(--paper);display:flex;gap:20px;align-items:flex-start}
.sm-promise svg{width:44px;height:44px;flex:none}
.sm-promise h3{margin:0 0 8px;font-family:var(--serif);font-weight:400;font-size:clamp(22px,2.2vw,28px);line-height:1.2}
.sm-promise h3 span{color:var(--sand-text)}
.sm-promise p{margin:0;font-size:15px;line-height:1.65;color:var(--text-2)}
.sm-not{margin:24px 0 0;font-size:15px;line-height:1.65;color:var(--text-2)}
.sm-not b{color:var(--ink);font-weight:600}
.sm-projects{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(32px,5vw,72px);align-items:start;margin-bottom:clamp(40px,5vw,64px)}
.sm-projects p{margin:0 0 16px;font-size:17px;line-height:1.65;color:var(--text-2)}
.sm-strip{margin:0 0 32px}
.sm-caption{margin:0 0 24px;font-size:14px;color:var(--muted)}
@media (max-width:960px){
.sm-row{grid-template-columns:minmax(0,1fr)}
.sm-row__label{border-right:0;border-bottom:1px solid var(--line);padding:20px 22px}
.sm-items{grid-template-columns:minmax(0,1fr)}
.sm-items>div{border-left:0;border-top:1px solid var(--edge);padding:18px 22px}
.sm-items>div:first-child{border-top:0}
.sm-price,.sm-projects{grid-template-columns:minmax(0,1fr)}
}
@media (max-width:640px){
.svc-hero .button,.sm-pricebox .button{width:100%}
.sm-promise{flex-direction:column;gap:14px}
.sm-value table{font-size:15px}
.sm-value tr.tot s{font-size:16px;white-space:nowrap}
.sm-strip{grid-template-columns:minmax(0,1fr)}
.sm-strip>div,.sm-strip>div:nth-child(3){border-left:0;padding-left:0}
}
</style>
"""


def services():
    # v2 page (approved 2026-12-12): rendered from a full-page template kept in tools/templates/services-v2.html.
    # Remove that file to fall back to the generated v1 page below.
    tpl = ROOT / "tools/templates/services-v2.html"
    if tpl.exists():
        import re as _re
        page = tpl.read_text()
        # keep the template's consent script current: swap whatever cookie-choice script it carries for CLARITY
        page = _re.sub(r"<script>\n\(function \(\) \{\n  var KEY = 'cpg-cookie-choice'.*?</script>\n", lambda m: CLARITY, page, count=1, flags=_re.S)
        write("services/index.html", add_clarity(page))
        return
    cases = [
        ("Case Study 01", "1.4%", "4.31%", "$69.40", "$85.07", "$4,000/m", "$17,000/m", "Complete conversion-focused rebuild · Clear offer stack · Urgency layering · Proper mobile hierarchy"),
        ("Case Study 02", "3.3%", "4.73%", "$78.04", "$91.00", "$84,150/m", "$138,924/m", "Structured proof · Full PDP restructuring · Clear offer stack · Bundle logic and AOV lift strategy"),
        ("Case Study 03", "0.52%", "1.19%", "$315.45", "$316.79", "$27,727/m", "$47,019/m", "Bundle logic · Trust badges and social proof placement · Clear offer stack · UGC placement · Mobile-first optimization"),
    ]
    cc = "".join(f"""<article class="svc-case"><header><small>{n}</small><span>DTC brand on Shopify</span></header>
<dl><div><dt>CVR</dt><dd><s>{a}</s><b class="big">{b}</b></dd></div><div><dt>AOV</dt><dd><s>{c}</s><b>{d}</b></dd></div><div><dt>Revenue</dt><dd><s>{f}</s><b>{g}</b></dd></div></dl>
<footer><strong>What we changed</strong>{w}</footer></article>""" for n, a, b, c, d, f, g, w in cases)
    shead = """<header class="site-header">
<div class="site-header__inner">
<a class="logo" href="/"><span class="logo__mark" aria-hidden="true"></span>ConvertCPG</a>
<nav class="site-nav" id="site-nav" aria-label="Main">
<a href="#included">What you get</a>
<a href="#price">Price</a>
<a href="#process">How it works</a>
<a href="#projects">One-time projects</a>
<a class="pill" href="#call" data-open-cal>Book a 20-minute call</a>
</nav>
<button class="menu-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-nav"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 8h16M4 16h16"></path></svg></button>
</div>
</header>
"""
    rows = [
        ("Month one", "<b>The store overhaul</b>Included in the price. Done in your first 30 days.", True, [
            ("Speed optimization", "We measure the store, speed it up, and show you before and after."),
            ("App audit and cleanup", "Every app checked. We remove what you pay for and don't use, and the leftover code with it."),
            ("Full conversion audit", "Every page a shopper touches, from the home page to checkout. You get the full list, in order of impact."),
            ("Baseline numbers", "Conversion rate, speed and uptime recorded on day one, so every month after has something to beat."),
        ]),
        ("Every week", "", False, [
            ("Unlimited requests", "Worked one at a time. Most are done within 1 business day."),
            ("Ongoing improvements, whether you ask or not", "The audit gives us a list of improvements in order of impact. We work through it every week, so the store keeps getting better even when you're too busy to send anything."),
            ("A short Monday note", "What we shipped, your three numbers, one thing we noticed in how shoppers use the store, and what's next."),
        ]),
        ("Every month", "", False, [
            ("A monthly performance report", "What changed, what the numbers did, and what we recommend. If the next step is outside the store, like traffic or pricing, we say so."),
            ("A 30-minute call with Biagio", "You talk through the month and what comes next."),
        ]),
        ("Every quarter", "", False, [
            ("A strategy review and a 90-day plan", "We look at what worked and how shoppers are using the store now, then set the next three months."),
            ("A readiness check before your big sales", "The store gets checked before your biggest days."),
        ]),
    ]
    rr = ""
    for title, sub, first, items in rows:
        its = "".join(f"<div><b>{b}</b>{t}</div>" for b, t in items)
        rr += (f'<div class="sm-row{" sm-row--first" if first else ""}"><div class="sm-row__label"><h3>{title}</h3>'
               + (f"<span>{sub}</span>" if sub else "") + f'</div><div class="sm-items" style="--n:{len(items)}">{its}</div></div>\n')
    rr += f"""<div class="sm-row"><div class="sm-row__label"><h3>Always</h3></div><div class="sm-items" style="--n:3">
<div class="sm-expert">{pic(IMG + "biagio-portrait", "Biagio Mendolia", 960, 1200, [480, 960], "56px")}<span><b>A named expert</b>Biagio Mendolia, 10 years building and running Shopify stores. You talk to him, not a ticket queue.</span></div>
<div><b>A store that gets watched</b>Uptime, speed and shopper behavior. If something needs attention, you hear it from us first.</div>
<div><b>Nothing goes live without a yes</b>You see a preview first. Anything that touches prices or discounts needs your approval.</div>
</div></div>
"""
    body = f"""{shead}
<main id="content">
<section class="svc-hero">
<span class="badge">ConvertCPG Store Management</span>
<h1><span>Your whole Shopify store, managed.</span><span class="sand">One flat price.</span></h1>
<p class="lead">For brand owners who want a Shopify expert on call, keeping the store at its best, without agency prices.</p>
<a class="button" href="#call" data-open-cal>Book a 20-minute call</a>
<p class="svc-hero__note"><b>$750 a month for the next 5 clients,</b> locked for as long as you stay.</p>
</section>

<section class="section" id="included" style="padding-top:clamp(24px,4vw,56px)">
<div class="section-head">
<div><div class="kicker kicker--plain" style="margin-bottom:14px">What you get</div><h2 class="h2">One plan. Everything in it.</h2></div>
<p>Month one is a full store overhaul. After that, the store keeps getting better every week.</p>
</div>
<div class="sm-rows">
{rr}</div>
</section>

<section class="section section--tint" id="price">
<div class="section-head">
<div><div class="kicker kicker--plain" style="margin-bottom:14px">Price</div><h2 class="h2">One flat price.</h2></div>
<p>No hourly bills, no tiers. Cancel any time with 30 days' notice.</p>
</div>
<div class="sm-price">
<div class="sm-pricebox">
<small>Next 5 clients</small>
<div class="now"><b>$750</b><span>a month</span></div>
<p><b>$750 a month for the next 5 clients, locked for as long as you stay.</b></p>
<div class="sm-tags"><span>5 spots at this price</span></div>
<div class="rule" aria-hidden="true"></div>
<p>No hourly bills, no tiers. Cancel any time with 30 days' notice.</p>
<a class="button button--light" href="#call" data-open-cal>Book a 20-minute call</a>
</div>
<div class="sm-value">
<h3>What month one would cost you elsewhere</h3>
<table>
<tr><td>Speed optimization</td><td>$399 one time</td></tr>
<tr><td>App audit and cleanup</td><td>$349 one time</td></tr>
<tr><td>Conversion audit</td><td>$750 one time</td></tr>
<tr><td>Agency store retainer</td><td>$1,500 to $2,000 a month</td></tr>
<tr class="tot"><td>Month one, bought separately</td><td><s>About $3,000 to $3,500</s></td></tr>
</table>
<p>Typical prices for the same work bought one piece at a time. <b>For the next 5 clients, month one is $750.</b> That is about $2,250 to $2,750 less in month one.</p>
</div>
</div>
<div class="sm-promise">
<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="#0F0F0E"/><path d="m20 33 8 8 16-17" fill="none" stroke="#C9A87C" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div>
<h3><span>First-month promise.</span> If the overhaul alone wasn't worth what you paid, tell us in the first 30 days. We refund the month and you keep the work.</h3>
<p>The promise covers your first month, once. Ask by email within 30 days of your start date. A refund ends the plan, and the work already live on your store stays yours.</p>
</div>
</div>
<p class="sm-not"><b>What it does not cover:</b> paid ads, email and SMS, photo and video, and full store rebuilds. A rebuild is quoted separately as a <a href="#projects">one-time project</a>.</p>
</section>

<section class="section section--ink" id="process">
<div class="kicker kicker--plain" style="color:var(--sand)">How it works</div>
<h2 class="h2" style="margin:14px 0 48px">Four steps.</h2>
<div class="process">
<div><b>01</b><h3>A 20-minute call</h3><p>We look at your store together.</p></div>
<div><b>02</b><h3>You give access</h3><p>Through a Shopify collaborator request. We never ask for your password.</p></div>
<div><b>03</b><h3>You send requests</h3><p>Through a simple form. You get a reply within 1 business day.</p></div>
<div><b>04</b><h3>You approve, it goes live</h3><p>You approve the preview, it goes live, and you get a note of what changed.</p></div>
</div>
</section>

<section class="section" id="projects">
<div class="sm-projects">
<div>
<div class="kicker kicker--plain" style="margin-bottom:14px">One-time projects</div>
<h2 class="h2" style="font-size:clamp(34px,4vw,54px)">Need a full rebuild?</h2>
</div>
<div>
<p>A full store rebuild is not part of the monthly plan. It is quoted separately as a one-time project: an audit of where the store loses sales, a rebuild of the pages that matter, offer and bundle work, and a 30-day performance check.</p>
<p>Tell us about your project on a <a href="#call" data-open-cal>20-minute call</a>, or email <a href="mailto:support@convertcpg.com">support@convertcpg.com</a>.</p>
<p><b style="color:var(--ink);font-weight:600">Agencies:</b> I take on overflow and white-label Shopify work at $100 an hour or a fixed price per project. Email <a href="mailto:support@convertcpg.com">support@convertcpg.com</a>.</p>
</div>
</div>
<p class="sm-caption">Numbers from past client projects. Case studies show the same brand, before and after a rebuild. Not results from Store Management.</p>
<div class="strip strip--3 sm-strip" aria-label="Past project results in numbers">
<div><b>3x</b><span>Conversion rate on one client store, 1.4% to 4.31%</span></div>
<div><b>84%</b><span>Client success rate</span></div>
<div><b>3.12%</b><span>Avg conversion rate for brands</span></div>
</div>
<div class="svc-cases">{cc}</div>
</section>

<section class="section audit" style="padding-top:0">
<div style="display:flex;flex-direction:column;gap:18px">
<div class="kicker kicker--plain">Free Audit Prompts</div>
<h2 class="h2" style="font-size:clamp(34px,4vw,54px)">Find your store's leaks in 20 minutes</h2>
<p class="lead">Get the 7-prompt AI CRO audit we run on real CPG stores, free. Plus one store teardown a week. No spam, unsubscribe anytime.</p>
</div>
<div>
<form id="audit-form" action="https://convertcpg-subscribe.convertcpg.workers.dev" method="POST">
<label class="field" style="gap:8px"><span>Email</span><input type="email" name="email" required autocomplete="email" placeholder="you@yourbrand.com"></label>
<button class="button" type="submit">Get the audit</button>
<p>Delivered instantly. Reply with your store URL and we might tear it down on the channel.</p>
</form>
<p id="audit-status" class="form-msg" role="status" hidden style="background:var(--ok-bg);color:var(--ok)"></p>
</div>
</section>

<section class="final" id="call">
<div class="kicker kicker--plain" style="color:var(--sand)">ConvertCPG Store Management</div>
<h2 style="font-size:clamp(34px,4.6vw,64px)">Start with a <span style="white-space:nowrap">20-minute</span> call.</h2>
<p style="max-width:680px">We look at your store together. $750 a month for the next 5 clients, locked for as long as you stay.</p>
<a class="button button--light" href="{CAL}" data-open-cal>Book a 20-minute call</a>
<p style="font-size:14px;color:#9A9892">Or email <a href="mailto:support@convertcpg.com" style="color:inherit">support@convertcpg.com</a>.</p>
</section>
</main>

<dialog class="cal" id="cal" aria-label="Book a 20-minute call">
<header><span>Book a 20-minute call</span><button type="button" data-close-cal aria-label="Close">×</button></header>
<iframe title="Book an appointment" data-src="{CAL}"></iframe>
</dialog>
"""
    desc = "Your whole Shopify store, managed for one flat monthly price. A named Shopify expert, a month-one store overhaul and unlimited requests. Start with a 20-minute call."
    jsonld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"ConvertCPG",'
              '"legalName":"The Mendolia Group Corp","url":"https://convertcpg.com/services/","logo":"https://convertcpg.com/assets/convert-cpg.png",'
              '"image":"https://convertcpg.com/og-image.jpg","description":"ConvertCPG Store Management. Your whole Shopify store, managed for one flat monthly price.",'
              '"serviceType":"Shopify store management","areaServed":"Worldwide"}</script>\n')
    foot = FOOTER
    write("services/index.html", head("Shopify Store Management, One Flat Price · ConvertCPG", desc,
                                      "/services/", og_image="/og-image.jpg", extra=jsonld + SVC_CSS) + body + foot + "</body>\n</html>\n")


# ---------------------------------------------------------------- SUPPORT (refresh shared chrome)
def support():
    p = ROOT / "conviction/support/index.html"
    s = p.read_text()
    s = re.sub(r'<header class="site-header">.*?</header>\n', lambda m: header("support"), s, count=1, flags=re.S)
    s = re.sub(r'<footer class="site-footer">.*?</footer>\n(<script src="/assets/conviction.js" defer></script>\n)?', lambda m: FOOTER, s, count=1, flags=re.S)
    s = s.replace('<a href="/">See ConvertCPG services →</a>', '<a href="/services/">See setup and CRO services →</a>')
    p.write_text(tag_listing(add_clarity(s), "conviction/support/index.html"))
    print("Refreshed conviction/support/index.html")


def docs_header():
    """The docs page is built by build-docs.py from an external file; keep its nav in sync."""
    p = ROOT / "conviction/docs/index.html"
    s = p.read_text()
    s = re.sub(r'<header class="site-header">.*?</header>\n', lambda m: header("docs"), s, count=1, flags=re.S)
    p.write_text(s)
    print("Refreshed header on conviction/docs/index.html")


if __name__ == "__main__":
    home()
    conviction_page()
    about()
    faq()
    services()
    support()
    docs_header()
    for path, active in [("conviction/docs/index.html", "docs"), ("conviction/support/index.html", "support"), ("apps/where-to-buy/docs/index.html", "app"),
                         ("apps/where-to-buy/support/index.html", "app"), ("apps/where-to-buy/privacy/index.html", "app")]:
        f = ROOT / path
        f.write_text(refresh_page(f.read_text(), active, path, "/assets/conviction/img/sowfield-hero.jpg" if path.startswith("conviction/") else "/assets/apps/locator/finder.jpg"))
        print("Refreshed", path)
    import site_pages
    site_pages.build(HOME_CSS, write)
    import check_page
    check_page.build(write)
