#!/usr/bin/env python3
"""Generate static redirect pages for go.terrace.zone from links.tsv. Run, then commit + push."""
import html, os, shutil
ROOT = os.path.dirname(os.path.abspath(__file__))
PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>go.terrace.zone/{slug}</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={u}">
<link rel="canonical" href="{u}">
<script>location.replace({j})</script>
<style>body{{background:#33204f;color:#f0e8fa;font:16px/1.5 system-ui,sans-serif;display:grid;place-items:center;min-height:100vh;margin:0}}a{{color:#c9b4ec}}</style>
</head><body><p>Redirecting… <a href="{u}">tap here</a> if nothing happens.</p></body></html>
"""
import json
links = []
for line in open(os.path.join(ROOT, "links.tsv")):
    line = line.rstrip("\n")
    if not line.strip() or line.startswith("#"):
        continue
    slug, url = line.split("\t", 1)
    links.append((slug.strip(), url.strip()))
# wipe generated dirs (marked with .generated)
for d in os.listdir(ROOT):
    p = os.path.join(ROOT, d)
    if os.path.isdir(p) and os.path.exists(os.path.join(p, ".generated")):
        shutil.rmtree(p)
for slug, url in links:
    for s in {slug, slug.upper()}:
        p = os.path.join(ROOT, s); os.makedirs(p, exist_ok=True)
        open(os.path.join(p, "index.html"), "w").write(PAGE.format(slug=html.escape(slug), u=html.escape(url, quote=True), j=json.dumps(url)))
        open(os.path.join(p, ".generated"), "w").write("")
print(len(links), "links")
