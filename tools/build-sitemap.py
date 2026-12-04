#!/usr/bin/env python3
"""Rebuild sitemap.xml from every page on the site (added 2026-12-04).

Every index.html is listed unless it says noindex. lastmod is the date of the last commit that
touched the page, or today if the page has changes not committed yet. Run it last, after
build-site.py and build-blog.py, and before committing.

Usage: python3 tools/build-sitemap.py
"""
import datetime as dt
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://convertcpg.com"
FIRST = ["", "apps/where-to-buy/", "apps/where-to-buy/docs/", "blog/"]


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout.strip()


def lastmod(rel):
    if git("status", "--porcelain", "--", rel):
        return dt.date.today().isoformat()
    return git("log", "-1", "--format=%cs", "--", rel) or dt.date.today().isoformat()


def main():
    pages = {}
    for f in ROOT.rglob("index.html"):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith((".git/", "tools/", "assets/", "blog-src/")):
            continue
        text = f.read_text(errors="ignore")
        if 'name="robots" content="noindex"' in text:
            continue
        url_path = rel[: -len("index.html")]
        pages[url_path] = lastmod(rel)
    order = [p for p in FIRST if p in pages] + sorted(p for p in pages if p not in FIRST)
    rows = [f"  <url><loc>{SITE}/{p}</loc><lastmod>{pages[p]}</lastmod></url>" for p in order]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n"
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    print(f"Wrote sitemap.xml ({len(rows)} pages)")


if __name__ == "__main__":
    main()
