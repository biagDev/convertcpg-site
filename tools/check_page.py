"""The free PDF page at /check/ (After-the-Holidays Store Check)."""
from site_layout import head, header, tail

PDF = "/assets/downloads/after-the-holidays-store-check.pdf"
IMG = "/assets/downloads/store-check-page-"
CSS = """<style>
.ck{display:grid;grid-template-columns:1.05fr .95fr;gap:64px;align-items:center;max-width:1180px;margin:0 auto;padding:72px 32px}
.ck h1{margin:14px 0 18px;font-size:clamp(34px,4.6vw,58px);line-height:1.05}
.ck .lead{margin:0 0 28px}
.ck-btn{display:inline-block;padding:16px 30px;border-radius:999px;background:#0f0f0e;color:#fff;font-size:17px;font-weight:600;text-decoration:none}
.ck-btn:hover{background:#33322f;color:#fff}
.ck-btn:focus-visible{outline:3px solid #c8a578;outline-offset:3px}
.ck h1 span{white-space:nowrap}
.ck .fine{margin:14px 0 0;font-size:15px;color:var(--muted)}
.ck__stack{position:relative;padding:0 13% 6% 0}
.ck__stack img{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--line);box-shadow:0 18px 44px rgba(15,15,14,.16)}
.ck__stack img+img{position:absolute;right:0;bottom:0;width:52%}
.ck-in{max-width:1180px;margin:0 auto;padding:16px 32px 80px}
.ck-in h2{font-family:var(--serif);font-weight:400;font-size:clamp(30px,3.6vw,42px);margin:0 0 24px}
.ck-cols{display:grid;grid-template-columns:1.5fr 1fr;gap:20px}
.ck-cols section{padding:28px;border:1px solid var(--line);border-radius:18px}
.ck-cols h3{margin:0 0 14px;font-family:var(--serif);font-weight:400;font-size:25px}
.ck-cols ol{margin:0;padding-left:22px;font-size:17px;line-height:1.85;color:var(--text-2)}
.ck-cols section:first-child ol{columns:2;column-gap:32px}
.ck-by{margin:26px 0 0;font-size:17px;line-height:1.6;color:var(--text-2);max-width:720px}
@media(max-width:820px){.ck{grid-template-columns:1fr;gap:40px;padding:40px 20px}.ck-in{padding:8px 20px 56px}.ck-cols{grid-template-columns:1fr}.ck-cols section:first-child ol{columns:1}.ck-btn{display:block;text-align:center}}
</style>"""


def build(write):
    button = f'<a class="ck-btn" href="{PDF}" download>Download the free PDF</a>'
    body = f"""{header(None)}
<main id="content">
<div class="ck">
<div>
<div class="eyebrow">Free PDF for Shopify brands</div>
<h1 class="display">The <span>After-the-Holidays</span> Store Check</h1>
<p class="lead">10 things to look at on your store before January gets going. Each one tells you where to look, what to watch for and how to fix it.</p>
{button}
<p class="fine">7 pages. No email needed.</p>
</div>
<div class="ck__stack"><img src="{IMG}1.jpg" width="850" height="1100" alt="Cover of the After-the-Holidays Store Check"><img src="{IMG}2.jpg" width="850" height="1100" alt="A page from the PDF with before and after drawings"></div>
</div>
<div class="ck-in">
<h2>What's in it</h2>
<div class="ck-cols">
<section><h3>What the holidays left behind</h3><ol><li>The top bar and the pop-up</li><li>Shipping cutoff dates</li><li>Sale prices</li><li>Discount codes</li><li>Gift wording</li><li>Extended return dates</li></ol></section>
<section><h3>Your best seller's page</h3><ol start="7"><li>Photos</li><li>Shipping</li><li>Returns</li><li>The description</li></ol></section>
</div>
<p class="ck-by">The last page is a tick list you can print. I'm Biagio, and I've spent 10 years building and running Shopify stores. If you get stuck on one of the checks, email me at <a href="mailto:support@convertcpg.com">support@convertcpg.com</a>.</p>
</div>
</main>
"""
    write("check/index.html", head("The After-the-Holidays Store Check, free PDF · ConvertCPG",
          "A free PDF for Shopify brands: 10 things to look at on your store after the holidays, where to look, what to watch for and how to fix it.",
          "/check/", extra=CSS) + body + tail())
