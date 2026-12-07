import json, csv, urllib.request, collections, pathlib
BASE = "http://68.210.144.14:8000/api/offers"
out = pathlib.Path(__file__).resolve().parent.parent / "data"
offers, page = [], 1
while True:
    with urllib.request.urlopen(f"{BASE}?page={page}&page_size=100", timeout=30) as r:
        d = json.load(r)
    offers += d["offers"]
    if page >= d["total_pages"]: break
    page += 1
with open(out/"offers.csv","w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["offer_id","title","company","city","sector","source","published_date","duration_months","source_url"])
    for o in offers: w.writerow([o["id"],o["title"],o["company"],o["city"],o["sector"] or "Non précisé",o["source"],o["published_date"],o["duration_months"] if o["duration_months"] is not None else "",o["source_url"]])
rows = [(o["id"], s) for o in offers for s in o["skills"]]
with open(out/"offer_skills.csv","w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["offer_id","skill"]); w.writerows(rows)
print("offers:", len(offers), "| offer-skill rows:", len(rows))
print("Top villes:", collections.Counter(o["city"] for o in offers).most_common(8))
print("Top secteurs:", collections.Counter(o["sector"] or "Non précisé" for o in offers).most_common(8))
print("Top skills:", collections.Counter(s for _,s in rows).most_common(15))
print("Top entreprises:", collections.Counter(o["company"] for o in offers).most_common(8))
print("Par source:", collections.Counter(o["source"] for o in offers))
print("Par mois:", sorted(collections.Counter((o["published_date"] or "")[:7] for o in offers).items()))
