#!/usr/bin/env python3
"""Regenerate every absolute public URL from ONE config value.

Static hosting cannot rewrite canonical tags at request time, so this
script is the single switch: edit baseUrl in site.config.json, run this
script, redeploy. Canonical, Open Graph, Twitter, JSON-LD, sitemap and
robots URLs all update together. Internal links stay clean and relative
so they never need editing.
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def main(root=ROOT):
    with open(os.path.join(root, "site.config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    base = cfg["baseUrl"].rstrip("/")
    if not re.match(r"^https://[^\s/]+(/[^\s]*)?$", base):
        sys.exit("baseUrl must be an https URL with no trailing slash, e.g. https://www.example.com")
    routes = cfg["routes"]
    changed = 0
    for route in routes:
        rel = "index.html" if route == "/" else os.path.join(route.strip("/"), "index.html")
        path = os.path.join(root, rel)
        html = open(path, encoding="utf-8").read()
        url = base + route
        new = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r"\g<1>" + url + r"\g<2>", html)
        new = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r"\g<1>" + url + r"\g<2>", new)
        new = re.sub(r'(<meta property="og:image" content=")[^"]*(")', r"\g<1>" + base + r"/assets/img/hero-estate.svg\g<2>", new)
        new = re.sub(r'(<meta name="twitter:image" content=")[^"]*(")', r"\g<1>" + base + r"/assets/img/hero-estate.svg\g<2>", new)
        new = re.sub(r'("url":\s*")[^"]*(")', r"\g<1>" + url + r"\g<2>", new, count=1)
        if new != html:
            open(path, "w", encoding="utf-8").write(new); changed += 1
    # 404 canonical points at site root
    p404 = os.path.join(root, "404.html")
    if os.path.isfile(p404):
        html = open(p404, encoding="utf-8").read()
        new = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r"\g<1>" + base + r"/\g<2>", html)
        new = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r"\g<1>" + base + r"/\g<2>", new)
        new = re.sub(r'(<meta property="og:image" content=")[^"]*(")', r"\g<1>" + base + r"/assets/img/hero-estate.svg\g<2>", new)
        new = re.sub(r'(<meta name="twitter:image" content=")[^"]*(")', r"\g<1>" + base + r"/assets/img/hero-estate.svg\g<2>", new)
        new = re.sub(r'("url":\s*")[^"]*(")', r"\g<1>" + base + r"/\g<2>", new, count=1)
        if new != html:
            open(p404, "w", encoding="utf-8").write(new); changed += 1
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{base}{r}</loc></url>" for r in routes]
    sm.append("</urlset>")
    open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    open(os.path.join(root, "robots.txt"), "w", encoding="utf-8").write(
        f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")
    print(f"baseUrl={base} pages_updated={changed} sitemap_routes={len(routes)}")
if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT)
