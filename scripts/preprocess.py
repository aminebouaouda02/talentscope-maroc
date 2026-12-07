import csv, re, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT/"data"
offers = list(csv.DictReader(open(D/"offers.csv", encoding="utf-8")))
skills = list(csv.DictReader(open(D/"offer_skills.csv", encoding="utf-8")))

CITY_MAP = {
 "Tangier, MA":"Tanger","Tangier-Médina 90040":"Tanger",
 "Kenitra, MA":"Kénitra","Mohammedia":"Mohammédia","Préfecture de Mohammédia":"Mohammédia",
 "Al Fqih Ben Çalah":"Fquih Ben Salah","Fkih Ben Salah":"Fquih Ben Salah",
 "Ain-Chock 20190":"Casablanca","Ain-Sebaa 20250":"Casablanca","Roches Noires":"Casablanca","Mechouar, MA":"Casablanca",
 "Guéliz":"Marrakech","Guéliz 40010":"Marrakech",
 "Préfecture d'Inezgane-Aït Melloul":"Aït Melloul",
 "Morocco":"Maroc","Tout le Maroc":"Maroc","Remote":"Télétravail","Nihit, MA":"Nihit",
}
def clean_city(c):
    c = re.sub(r"\s+", " ", (c or "").strip())
    c = re.sub(r"\s+\d{5}$", "", c)
    return CITY_MAP.get(c, c)
def clean_company(c):
    c = re.sub(r"\s+", " ", (c or "").strip())
    if c == "": return "Non précisé"
    if c.lower() == "entreprise": return "Entreprise (anonyme)"
    if c == "Societe Generale": return "Société Générale"
    return c

before_cities = len(set(o["city"] for o in offers))
before_comp = len(set(o["company"].strip() for o in offers))
for o in offers:
    o["city"] = clean_city(o["city"])
    o["company"] = clean_company(o["company"])
    o["title"] = re.sub(r"\s+", " ", o["title"].strip())
    o["annee_mois"] = o["published_date"][:7] if o["published_date"] else ""
seen, sk2 = set(), []
for s in skills:
    k = (s["offer_id"], s["skill"].strip())
    if k not in seen: seen.add(k); sk2.append({"offer_id":k[0], "skill":k[1]})

with open(D/"offers_clean.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["offer_id","title","company","city","sector","source","published_date","annee_mois","duration_months","source_url"]); w.writeheader(); w.writerows(offers)
with open(D/"offer_skills_clean.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["offer_id","skill"]); w.writeheader(); w.writerows(sk2)
print(f"Villes distinctes : {before_cities} -> {len(set(o['city'] for o in offers))}")
print(f"Entreprises distinctes : {before_comp} -> {len(set(o['company'] for o in offers))}")
print("Top villes propres:", collections.Counter(o["city"] for o in offers).most_common(8))
print("SG après fusion:", sum(1 for o in offers if o["company"]=="Société Générale"))
print(f"Lignes compétences : {len(skills)} -> {len(sk2)} (doublons retirés)")
print(f"Offres : {len(offers)} (aucune supprimée) ; dates absentes conservées vides : {sum(1 for o in offers if not o['published_date'])}")
