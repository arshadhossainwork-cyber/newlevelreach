#!/usr/bin/env python3
"""Static QA sweep over site/.

Checks every page for broken internal links, missing images, dead anchors,
duplicate or over-long metadata, invalid JSON-LD, unlabelled images and
buttons, and verifies each distinct external URL actually responds.

Run:  python3 build/qa.py
"""

import concurrent.futures as cf
import glob
import json
import os
import re
import sys
import urllib.request
from collections import Counter, defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
UA = {"User-Agent": "Mozilla/5.0 (compatible; nlr-site-qa/1.0)"}

problems = defaultdict(list)


def add(kind, msg):
    problems[kind].append(msg)


def main():
    os.chdir(ROOT)
    pages = sorted(glob.glob("**/*.html", recursive=True))
    html = {p: open(p, encoding="utf-8").read() for p in pages}

    # ---- anchors available on each page
    anchors = {p: set(re.findall(r'\bid="([^"]+)"', h)) for p, h in html.items()}

    external = set()
    internal_checked = 0

    for p, h in html.items():
        d = os.path.dirname(p)

        for attr, url in re.findall(r'(href|src)="([^"]*)"', h):
            if not url:
                add("empty-href", f"{p}: empty {attr}")
                continue
            if url.startswith(("http://", "https://")):
                # bare preconnect origins legitimately 404 on a GET; skip them
                if 'rel="preconnect"' not in h[max(0, h.find(url) - 120):h.find(url)]:
                    external.add(url)
                continue
            if url.startswith(("mailto:", "tel:", "data:", "javascript:")):
                continue
            if url.startswith("#"):
                if url != "#" and url[1:] not in anchors[p]:
                    add("dead-anchor", f"{p}: {url}")
                continue

            internal_checked += 1
            path, _, frag = url.partition("#")
            target = os.path.normpath(os.path.join(d, path))
            if not os.path.exists(target):
                add("broken-link", f"{p}: {url}")
            elif frag and target in anchors and frag not in anchors[target]:
                add("dead-anchor", f"{p}: {url}")

        # ---- accessibility / correctness basics
        for tag in re.findall(r"<img\b[^>]*>", h):
            if 'alt="' not in tag:
                add("img-no-alt", f"{p}: {tag[:70]}")
        if h.count("<h1") != 1:
            add("h1-count", f"{p}: {h.count('<h1')} h1 tags")
        for m in re.finditer(r"<button\b([^>]*)>(.*?)</button>", h, re.S):
            attrs, inner = m.group(1), re.sub(r"<[^>]+>", "", m.group(2)).strip()
            if not inner and "aria-label" not in attrs:
                add("button-no-label", f"{p}: <button{attrs[:60]}>")

        # ---- JSON-LD
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try:
                json.loads(m.group(1))
            except Exception as e:
                add("bad-json-ld", f"{p}: {e}")

        # ---- template leakage
        for stray in re.findall(r"\{[a-z_]+\[?['\"]?[a-z_]*['\"]?\]?\}", h):
            if stray not in ("{}",):
                add("unrendered-template", f"{p}: {stray}")

    # ---- metadata quality
    titles, descs = Counter(), Counter()
    for p, h in html.items():
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        d = re.search(r'name="description" content="(.*?)"', h, re.S)
        if not t:
            add("no-title", p)
        else:
            titles[t.group(1)] += 1
        if not d:
            add("no-description", p)
        else:
            descs[d.group(1)] += 1
            n = len(re.sub(r"&\w+;", "x", d.group(1)))
            if n > 165:
                add("long-description", f"{p}: {n} chars")
    for t, c in titles.items():
        if c > 1:
            add("duplicate-title", f"{t} ({c}x)")
    for d, c in descs.items():
        if c > 1:
            add("duplicate-description", f"{d[:60]} ({c}x)")

    # ---- external URLs really respond
    def check(u):
        for method in ("HEAD", "GET"):
            try:
                req = urllib.request.Request(u, headers=UA, method=method)
                with urllib.request.urlopen(req, timeout=25) as r:
                    return u, r.status
            except Exception as e:
                last = e
        return u, f"ERROR {last}"

    print(f"pages: {len(pages)}   internal links checked: {internal_checked}")
    print(f"distinct external URLs: {len(external)}\n")
    with cf.ThreadPoolExecutor(8) as ex:
        for u, status in ex.map(check, sorted(external)):
            ok = status == 200
            print(f"  {'ok ' if ok else 'BAD'} {status:<6} {u[:88]}")
            if not ok:
                add("external-url", f"{u} -> {status}")

    print()
    if not problems:
        print("PASS - no problems found")
        return 0
    total = sum(len(v) for v in problems.values())
    print(f"{total} problem(s) across {len(problems)} categories:")
    for kind, items in sorted(problems.items()):
        print(f"\n[{kind}] {len(items)}")
        for i in items[:8]:
            print("   ", i)
        if len(items) > 8:
            print(f"    ... and {len(items) - 8} more")
    return 1


if __name__ == "__main__":
    sys.exit(main())
