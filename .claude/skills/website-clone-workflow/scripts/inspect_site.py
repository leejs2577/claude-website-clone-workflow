#!/usr/bin/env python3
import argparse
import re
import sys
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect a public website for cloning.")
    parser.add_argument("url", help="Public URL to inspect")
    args = parser.parse_args()

    resp = requests.get(args.url, timeout=30)
    resp.raise_for_status()
    html = resp.text
    soup = BeautifulSoup(html, "html.parser")

    print(f"URL: {args.url}")
    print(f"Status: {resp.status_code}")
    print(f"Title: {soup.title.get_text(strip=True) if soup.title else ''}")
    print(f"Content-Type: {resp.headers.get('content-type', '')}")
    print()

    css_links = []
    js_links = []
    for link in soup.find_all("link", href=True):
        href = urljoin(args.url, link["href"])
        if "stylesheet" in (link.get("rel") or []):
            css_links.append(href)

    for script in soup.find_all("script", src=True):
        js_links.append(urljoin(args.url, script["src"]))

    print("CSS:")
    for item in css_links[:20]:
        print(f"- {item}")
    print()

    print("JS:")
    for item in js_links[:20]:
        print(f"- {item}")
    print()

    framework_hints = []
    if "__NEXT_DATA__" in html or "_next/" in html:
        framework_hints.append("Next.js")
    if "__NUXT__" in html or "webpackJsonp" in html:
        framework_hints.append("Bundled SPA or Nuxt-like output")
    if "jquery" in html.lower():
        framework_hints.append("jQuery")
    if "react" in html.lower():
        framework_hints.append("React-related references")

    print("Framework hints:")
    for hint in framework_hints or ["No obvious framework hint"]:
        print(f"- {hint}")
    print()

    endpoints = sorted(
        set(
            re.findall(r'["\'](/[^"\']+)["\']', html)
            + re.findall(r'fetch\(\s*["\']([^"\']+)["\']', html)
        )
    )
    print("Endpoint/path hints:")
    for item in endpoints[:50]:
        print(f"- {item}")
    print()

    print("Top-level ids:")
    seen = 0
    for tag in soup.find_all(True):
        if tag.get("id"):
            print(f"- {tag.get('id')}")
            seen += 1
        if seen >= 30:
            break

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except requests.RequestException as exc:
        print(f"Request failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
