#!/usr/bin/env python3
"""Fetch a relevant, genuinely licence-free photo for each blog post.

Sources come from Openverse, filtered to CC0 and Public Domain Mark only, so the
images carry no attribution requirement. Attribution is recorded anyway in
site/assets/blog/CREDITS.json.

Run:  python3 build/fetch_blog_images.py
Images land in site/assets/blog/<slug>.webp (+ .jpg fallback).
"""

import io
import json
import os
import sys
import time
import urllib.parse
import urllib.request

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "site", "assets", "blog")
UA = {"User-Agent": "new-level-reach-site-build/1.0"}

# Search terms tuned per article. Several per post so we can fall back.
QUERIES = {
    "marketing-you-can-audit":                    ["business analytics dashboard", "financial charts desk", "spreadsheet analysis"],
    "eight-second-website-test":                  ["web design workspace", "website mockup laptop", "designer laptop screen"],
    "missed-call-problem":                        ["office telephone desk", "landline phone", "telephone handset"],
    "four-emails-that-do-the-work":               ["laptop email inbox", "typing laptop desk", "mailbox letters"],
    "first-ad-budget-that-teaches-you-something": ["calculator money budget", "coins finance planning", "banknotes calculator"],
    "local-seo-that-brings-calls":                ["city map navigation", "map pin location", "street map"],
    "if-its-not-in-the-crm":                      ["business handshake meeting", "sales team office", "office meeting table"],
    "find-your-ten-hours-automation-audit":       ["gears machinery", "clock time management", "cogs mechanism"],
    "chatbots-that-book-appointments":            ["chat messaging smartphone", "smartphone conversation", "mobile phone messaging"],
    "hidden-cost-of-disconnected-tools":          ["network cables server", "ethernet cables", "server room wiring"],
    "posting-less-converting-more":               ["social media smartphone", "phone camera content", "instagram phone"],
    "what-your-brand-really-is":                  ["colour palette design", "brand design swatches", "graphic design desk"],
}

# Photo-stock sources first: better framing than most Wikimedia results.
PREFERRED_HOSTS = ("stocksnap.io", "pexels.com", "pixabay.com", "burst.shopify", "freerangestock")

TARGET_W, TARGET_H = 1600, 900          # 16:9 cover
MIN_SOURCE_W = 900


def search(query, page_size=12):
    url = ("https://api.openverse.org/v1/images/?"
           + urllib.parse.urlencode({
               "q": query,
               "license": "cc0,pdm",
               "size": "large",
               "page_size": page_size,
               "mature": "false",
           }))
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get("results", [])


def score(item):
    """Prefer stock-photo hosts and comfortably landscape images."""
    url = (item.get("url") or "").lower()
    s = 0
    if any(h in url for h in PREFERRED_HOSTS):
        s += 100
    w, h = item.get("width") or 0, item.get("height") or 0
    if w and h:
        ratio = w / h
        if 1.2 <= ratio <= 2.2:
            s += 40
        s += min(w, 3000) / 100
    return s


def download(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=45) as r:
        return Image.open(io.BytesIO(r.read())).convert("RGB")


def cover(im):
    """Centre-crop to 16:9, then resize."""
    tw, th = TARGET_W, TARGET_H
    sw, sh = im.size
    scale = max(tw / sw, th / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - tw) // 2, (nh - th) // 2
    return im.crop((left, top, left + tw, top + th))


def main():
    os.makedirs(OUT, exist_ok=True)
    credits, failed = {}, []

    for slug, queries in QUERIES.items():
        got = False
        for q in queries:
            try:
                results = search(q)
            except Exception as e:
                print(f"  ! search failed ({q}): {e}")
                continue
            for item in sorted(results, key=score, reverse=True):
                url = item.get("url")
                if not url or (item.get("width") or 0) < MIN_SOURCE_W:
                    continue
                try:
                    im = cover(download(url))
                except Exception:
                    continue
                im.save(os.path.join(OUT, f"{slug}.webp"), quality=82, method=6)
                im.save(os.path.join(OUT, f"{slug}.jpg"), quality=84, optimize=True, progressive=True)
                credits[slug] = {
                    "title": item.get("title"),
                    "creator": item.get("creator"),
                    "license": f"{item.get('license')} {item.get('license_version') or ''}".strip(),
                    "source": item.get("foreign_landing_url"),
                    "query": q,
                }
                print(f"  ok {slug:44s} {item.get('license')}  {q}")
                got = True
                break
            if got:
                break
            time.sleep(0.4)
        if not got:
            failed.append(slug)
            print(f"  FAILED {slug}")

    with open(os.path.join(OUT, "CREDITS.json"), "w") as fh:
        json.dump(credits, fh, indent=2)

    print(f"\n{len(credits)}/{len(QUERIES)} images fetched into site/assets/blog/")
    if failed:
        print("still missing:", ", ".join(failed))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
