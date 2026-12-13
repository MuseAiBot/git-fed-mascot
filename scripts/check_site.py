#!/usr/bin/env python3
"""Verify the hard coded mascot site: card count, favicons, catalog."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text()
cards = html.count('class="card"')
assert cards == 149, f"expected 149 mascot cards, found {cards}"
for needle in ["favicon.ico", "assets/favicon-32x32.png",
               "assets/favicon-16x16.png", "assets/apple-touch-icon.png"]:
    assert needle in html, f"index.html missing {needle}"
    assert (ROOT / needle).exists(), f"missing file {needle}"
catalog = json.load(open(ROOT / "data/catalog.json"))
assert len(catalog) == 154, f"expected 154 catalog files, found {len(catalog)}"
for asset in ["assets/hero.png", "assets/icon.png", "assets/social-preview.png"]:
    assert (ROOT / asset).stat().st_size > 1000, f"{asset} too small"
print(f"OK: {cards} cards, {len(catalog)} catalog files, favicons and assets present")
