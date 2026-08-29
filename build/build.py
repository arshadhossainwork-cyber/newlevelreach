#!/usr/bin/env python3
"""Generate the New Level Reach static site into ../site.

Usage:  python3 build/build.py
"""

import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import chrome
import pages_core
import pages_blog
import pages_services
from content_blog import POSTS
from content_services import SERVICE_PAGES

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "site")


def write(relpath, html):
    path = os.path.join(OUT, relpath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)
    return relpath


def main():
    written = []

    # Top-level pages
    written.append(write("index.html", pages_core.home()))
    written.append(write("services.html", pages_core.services_index()))
    written.append(write("about.html", pages_core.about()))
    written.append(write("contact.html", pages_core.contact()))
    written.append(write("blog.html", pages_core.blog_index()))

    # Service detail pages
    for s in SERVICE_PAGES:
        written.append(write(f"services/{s['slug']}.html", pages_services.service(s)))

    # Blog articles
    for p in POSTS:
        written.append(write(f"blog/{p['slug']}.html", pages_blog.article(p)))

    # robots.txt
    write("robots.txt", f"""User-agent: *
Allow: /

Sitemap: {chrome.SITE}/sitemap.xml
""")

    # sitemap.xml
    today = date.today().isoformat()
    urls = [("", "weekly", "1.0"),
            ("services.html", "monthly", "0.9"),
            ("blog.html", "weekly", "0.9"),
            ("about.html", "monthly", "0.8"),
            ("contact.html", "monthly", "0.8")]
    urls += [(f"services/{s['slug']}.html", "monthly", "0.8") for s in SERVICE_PAGES]
    urls += [(f"blog/{p['slug']}.html", "monthly", "0.7") for p in POSTS]

    entries = "\n".join(
        f"""  <url>
    <loc>{chrome.SITE}/{loc}</loc>
    <lastmod>{today}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{pri}</priority>
  </url>"""
        for loc, freq, pri in urls
    )
    write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}
</urlset>
""")

    print(f"Wrote {len(written)} HTML pages + robots.txt + sitemap.xml to site/")
    print(f"  {len(SERVICE_PAGES)} service pages, {len(POSTS)} blog posts")


if __name__ == "__main__":
    main()
