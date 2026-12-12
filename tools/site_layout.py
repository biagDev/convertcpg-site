"""Shared head, header and footer for the ConvertCPG / Conviction pages."""
import html, re

# Source Serif 4 is self-hosted: @font-face rules at the top of /assets/conviction.css (2026-12-04).
# This string is what pages used to carry; refresh_page() removes it from pages not built here.
OLD_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
             '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
             '<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">\n')
FONTS = ""

# The Clarity snippet as pages carried it before 2026-12-04; add_clarity() swaps it for CLARITY.
OLD_CLARITY = """<script type="text/javascript">
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "yrv56geech");
</script>
"""

# Microsoft Clarity and Google Analytics 4 (G-6X5W4J8Y2T, added 2026-12-12) with a cookie choice (2026-12-04).
# - Visitors whose device time zone is in Europe (EEA, UK, Switzerland and neighbours) get a banner;
#   Clarity loads only after Accept.
# - Everyone else gets Clarity as before. Anyone can say no with "Cookie choices" in the footer.
# - A choice is kept in localStorage ("cpg-cookie-choice": yes/no). No means Clarity never loads.
# - Clarity is told ad storage is denied for everyone (consentv2); analytics is granted only on load.
# - 2026-12-12 PM (Google Search ads start 12/14): GA4 loads with ad_storage + ad_user_data GRANTED once it
#   loads (outside Europe, or after Accept) so the Google tag keeps the ad click id and Google Ads can count a
#   booking from an ad. ad_personalization stays denied: no remarketing lists. Decline denies everything.
#   Events: book_call_click (booking buttons), generate_lead (home help form sent). CPG_TAG_V marks the version.
CLARITY = """<script>
(function () {
  var KEY = 'cpg-cookie-choice', ID = 'yrv56geech', GA = 'G-6X5W4J8Y2T'; /* CPG_TAG_V2 */
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function put(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function inEurope() {
    try {
      var z = Intl.DateTimeFormat().resolvedOptions().timeZone || '';
      return /^(Europe\\/|Atlantic\\/(Canary|Madeira|Azores|Reykjavik|Faroe)|Arctic\\/Longyearbyen|Asia\\/(Nicosia|Famagusta))/.test(z);
    } catch (e) { return false; }
  }
  function loadGA() {
    if (window.__cpgGA) return;
    window.__cpgGA = 1;
    window.dataLayer = window.dataLayer || [];
    function gtag(){ dataLayer.push(arguments); }
    window.gtag = gtag;
    gtag('consent', 'default', { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'denied', analytics_storage: 'granted' });
    gtag('js', new Date());
    gtag('config', GA, { anonymize_ip: true });
    var g = document.createElement('script'); g.async = true; g.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA;
    document.head.appendChild(g);
    document.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('[data-open-cal], a[href*="calendar.google.com/calendar/appointments"]');
      if (b) gtag('event', 'book_call_click', { page_path: location.pathname });
    });
  }
  function load() {
    loadGA();
    if (window.__cpgClarity) return;
    window.__cpgClarity = 1;
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", ID);
    window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'granted' });
  }
  function close(box) { if (box && box.parentNode) box.parentNode.removeChild(box); }
  function banner() {
    if (document.getElementById('cpg-cc')) return;
    var box = document.createElement('div');
    box.id = 'cpg-cc';
    box.setAttribute('role', 'region');
    box.setAttribute('aria-label', 'Cookie choice');
    box.innerHTML = '<p>We use Microsoft Clarity and Google Analytics to see how people use this site, and Google Ads to count which ads bring people here. They set cookies. Is that OK? <a href="/privacy/#cookies">Privacy policy</a></p>'
      + '<div><button type="button" data-cc="yes">Accept</button><button type="button" data-cc="no">Decline</button></div>';
    var st = document.createElement('style');
    st.textContent = '#cpg-cc{position:fixed;left:16px;bottom:16px;z-index:1000;max-width:420px;padding:18px 20px;border:1px solid var(--line,#CFCCC4);border-radius:14px;background:var(--paper,#FAFAF7);color:var(--ink,#0F0F0E);box-shadow:0 18px 50px -20px rgba(20,20,18,.45);font-size:15px;line-height:1.5}'
      + '#cpg-cc p{margin:0 0 12px}#cpg-cc a{color:inherit}#cpg-cc div{display:flex;gap:10px}'
      + '#cpg-cc button{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--ink,#0F0F0E);font:inherit;font-weight:600;cursor:pointer;background:transparent;color:inherit}'
      + '#cpg-cc button[data-cc=yes]{background:var(--ink,#0F0F0E);color:var(--paper,#FAFAF7)}'
      + '@media (max-width:520px){#cpg-cc{left:8px;right:8px;bottom:8px;max-width:none}}';
    box.appendChild(st);
    box.addEventListener('click', function (e) {
      var v = e.target.getAttribute && e.target.getAttribute('data-cc');
      if (!v) return;
      put(v);
      if (v === 'yes') load();
      else { if (window.clarity) window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'denied' }); if (window.gtag) window.gtag('consent', 'update', { analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied' }); }
      close(box);
    });
    document.body.appendChild(box);
  }
  window.cpgCookieChoice = banner;
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-cookie-choice]');
    if (a) { e.preventDefault(); banner(); }
  });
  var c = get();
  if (c === 'yes' || (c === null && !inEurope())) load();
  else if (c === null) {
    if (document.body) banner(); else document.addEventListener('DOMContentLoaded', banner);
  }
})();
</script>
"""


def add_clarity(page):
    """Put the Microsoft Clarity tag right before </head>, once. Swaps the pre-2026-12-04 tag."""
    if OLD_CLARITY in page:
        return page.replace(OLD_CLARITY, CLARITY, 1)
    if "clarity.ms/tag" in page:
        if "CPG_TAG_V2" in page:
            return page
        # an older cookie-choice script (before CPG_TAG_V2): swap it for the current one
        swapped = re.sub(r"<script>\n\(function \(\) \{\n  var KEY = 'cpg-cookie-choice'.*?</script>\n", lambda m: CLARITY, page, count=1, flags=re.S)
        return swapped
    return page.replace("</head>", CLARITY + "</head>", 1)


LISTING = "https://apps.shopify.com/convertcpg-where-to-buy"

NAV = [
    ("Store Locator", "/apps/where-to-buy/", "app"),
    ("Conviction", "/conviction/", "conviction"),
    ("Services", "/services/", "services"),
    ("Blog", "/blog/", "blog"),
    ("About", "/about/", "about"),
]


def head(title, description, path, og_image="/assets/conviction/img/sowfield-hero.jpg", extra=""):
    url = "https://convertcpg.com" + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ConvertCPG">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://convertcpg.com{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FAFAF7">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/conviction.css">
{extra}{CLARITY}</head>
<body>
<a class="skip" href="#content">Skip to content</a>
"""


def header(active=None, cta=("Install the app", LISTING)):
    links = []
    for label, href, key in NAV:
        cur = ' aria-current="page"' if key == active and not href.startswith("/#") else ""
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    return f"""<header class="site-header">
<div class="site-header__inner">
<a class="logo" href="/"><span class="logo__mark" aria-hidden="true"></span>ConvertCPG</a>
<nav class="site-nav" id="site-nav" aria-label="Main">
{chr(10).join(links)}
<a class="pill pill--ghost" href="/apps/where-to-buy/support/">Store Locator support</a>
<a class="pill" href="{cta[1]}">{cta[0]}</a>
</nav>
<button class="menu-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-nav"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 8h16M4 16h16"></path></svg></button>
</div>
</header>
"""


FOOTER = """<footer class="site-footer">
<div class="site-footer__top">
<div><div class="site-footer__brand">ConvertCPG<span class="site-footer__partner">Shopify Partner</span></div><div>Shopify apps and themes for CPG brands.</div></div>
<div class="site-footer__links">
<a href="/apps/where-to-buy/">Store Locator</a>
<a href="/apps/where-to-buy/docs/">Store Locator docs</a>
<a href="/apps/where-to-buy/whats-new/">What's new</a>
<a href="https://apps.shopify.com/convertcpg-where-to-buy">Store Locator on the App Store</a>
<a href="/conviction/">Conviction theme</a>
<a href="/services/">Setup and CRO Services</a>
<a href="/blog/">Blog</a>
<a href="/about/">About</a>
<a href="/#help">Contact</a>
<a href="/privacy/">Privacy</a>
<a href="/terms/">Terms</a>
<a href="/privacy/#cookies" data-cookie-choice>Cookie choices</a>
</div>
</div>
<div class="site-footer__bottom"><span>© 2026 The Mendolia Group Corp, d/b/a ConvertCPG. All rights reserved.</span><a href="mailto:support@convertcpg.com">support@convertcpg.com</a></div>
</footer>
<script src="/assets/conviction.js" defer></script>
"""


def tail():
    return FOOTER + "</body>\n</html>\n"


def pic(base, alt, w, h, widths, sizes, lazy=True, high=False):
    """A responsive WebP <img>. base is the path without extension; files are base-<width>.webp."""
    srcset = ", ".join(f"{base}-{x}.webp {x}w" for x in widths)
    mid = widths[min(1, len(widths) - 1)]
    extra = ' loading="lazy"' if lazy else ""
    extra += ' fetchpriority="high"' if high else ""
    return (f'<img src="{base}-{mid}.webp" srcset="{srcset}" sizes="{sizes}" alt="{html.escape(alt)}" '
            f'width="{w}" height="{h}"{extra}>')


def tag_listing(text, path, medium="website"):
    """Add UTM tags to plain links to the App Store listing, so installs can be traced to a page.
    Only exact href="LISTING" links are touched; links that already carry a query string are left alone.
    Visible in reports only once the listing has a GA4 ID (Partner Dashboard > app > listing > Tracking)."""
    slug = path.replace("index.html", "").strip("/").replace("/", "-") or "home"
    tagged = (f'{LISTING}?utm_source=convertcpg.com&amp;utm_medium={medium}'
              f'&amp;utm_campaign=store-locator&amp;utm_content={slug}')
    return text.replace(f'href="{LISTING}"', f'href="{tagged}"')


SHARE_DEFAULT = "/assets/apps/locator/finder.jpg"


def refresh_page(text, active, path="", og_image=SHARE_DEFAULT):
    """Bring a page not built by these scripts up to date: header, footer, no Google Fonts,
    share image tags, tagged App Store links."""
    import re
    text = text.replace(OLD_FONTS, "")
    if 'property="og:image"' not in text:
        text = text.replace('<meta name="theme-color"',
                            f'<meta property="og:image" content="https://convertcpg.com{og_image}">\n'
                            '<meta name="twitter:card" content="summary_large_image">\n<meta name="theme-color"', 1)
    text = re.sub(r'<header class="site-header">.*?</header>\n', lambda m: header(active), text, count=1, flags=re.S)
    text = re.sub(r'<footer class="site-footer">.*?</footer>\n(<script src="/assets/conviction.js" defer></script>\n)?',
                  lambda m: FOOTER, text, count=1, flags=re.S)
    return tag_listing(add_clarity(text), path)
