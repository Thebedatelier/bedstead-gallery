"""Refresh stock.json from The Bed Atelier's public Shopify feed. Only SKUs in catalogue.json are kept."""
import json, urllib.request, datetime
cat = json.load(open("catalogue.json"))
skus = {s["sku"] for g in cat for s in g["sizes"] if s.get("src") != "birlea"}
# Birlea-only frames are not on the Atelier feed; their stock comes from stock_birlea.json (checked by hand on the Birlea portal)
try:
    birlea = json.load(open("stock_birlea.json")).get("available", {})
except FileNotFoundError:
    birlea = {}
birlea_skus = {s["sku"] for g in cat for s in g["sizes"] if s.get("src") == "birlea"}
avail = {}
for page in range(1, 6):
    req = urllib.request.Request(f"https://thebedatelier.co.uk/products.json?limit=250&page={page}", headers={"User-Agent": "bedstead-gallery-stock/1.0"})
    prods = json.load(urllib.request.urlopen(req, timeout=60))["products"]
    if not prods:
        break
    for p in prods:
        for v in p["variants"]:
            if v.get("sku") in skus:
                avail[v["sku"]] = bool(v.get("available"))
missing = skus - set(avail)
for s in missing:
    avail[s] = False  # not on the website any more: listed in "gone" so the page hides it instead of showing "Out of stock"
if len(avail) - len(missing) < 0.75 * len(skus):
    raise SystemExit(f"Feed looks incomplete ({len(avail)-len(missing)} of {len(skus)} SKUs found); stock.json left unchanged")
for s in birlea_skus:
    avail[s] = bool(birlea.get(s, False))
old = json.load(open("stock.json")).get("available", {})
out = {"checked": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
       "source": "thebedatelier.co.uk product feed", "available": dict(sorted(avail.items())), "gone": sorted(missing)}
json.dump(out, open("stock.json", "w"), separators=(",", ":"))
print(f"{sum(avail.values())} of {len(avail)} sizes available; {sum(old.get(k)!=v for k,v in avail.items())} changed")
