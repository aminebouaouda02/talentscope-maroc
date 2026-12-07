import csv, json, uuid, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT/"data"; PROJ = ROOT/"pbip"; SM = PROJ/"TalentScope_Maroc.SemanticModel"; RP = PROJ/"TalentScope_Maroc.Report"
for d in [SM/"definition"/"tables", RP/"definition"/"pages"]: d.mkdir(parents=True, exist_ok=True)

def clean_company(c):
    c = (c or "").strip()
    if c == "": return "Non précisé"
    if c.lower() == "entreprise": return "Entreprise (anonyme)"
    if c == "Societe Generale": return "Société Générale"
    return c
def mstr(s):
    if s is None: return "null"
    return '"' + str(s).replace('\\','\\\\').replace('"','""').replace('\n',' ').replace('\r',' ') + '"'

offers = list(csv.DictReader(open(DATA/"offers_clean.csv", encoding="utf-8")))
skills = list(csv.DictReader(open(DATA/"offer_skills_clean.csv", encoding="utf-8")))
rows = []
for o in offers:
    dur = o["duration_months"] if o["duration_months"] not in ("", None) else "null"
    rows.append("{" + ",".join([o["offer_id"], mstr(o["title"]), mstr(clean_company(o["company"])), mstr(o["city"]), mstr(o["sector"]), mstr(o["source"]), mstr(o["published_date"]) if o["published_date"] else "null", dur, mstr(o["source_url"])]) + "}")
m_offres = ('let\n\tSource = Table.FromRows({\n\t\t' + ",\n\t\t".join(rows) + '\n\t}),\n\t'
  'Typed = Table.TransformColumnTypes(Source, {{"offer_id", Int64.Type},{"title", type text},{"company", type text},{"city", type text},{"sector", type text},{"source", type text},{"published_date", type date},{"duration_months", Int64.Type},{"source_url", type text}})\nin\n\tTyped')
srows = ["{" + r["offer_id"] + "," + mstr(r["skill"]) + "}" for r in skills]
m_skills = ('let\n\tSource = Table.FromRows({\n\t\t' + ",\n\t\t".join(srows) + '\n\t}),\n\t'
  'Typed = Table.TransformColumnTypes(Source, {{"offer_id", Int64.Type},{"skill", type text}})\nin\n\tTyped')

def table_tmdl(name, cols, mexpr=None, dax=None):
    out = [f"table {name}"]
    for cn, dt in cols:
        out.append(f"\tcolumn {cn}\n\t\tdataType: {dt}\n\t\tsummarizeBy: none\n\t\tsourceColumn: {cn}\n")
    if mexpr:
        out.append("\tpartition {n} = m\n\t\tmode: import\n\t\tsource =\n\t\t\t{expr}\n".format(n=name, expr=mexpr.replace("\n","\n\t\t\t")))
    if dax:
        out.append("\tpartition {n} = calculated\n\t\tmode: import\n\t\tsource =\n\t\t\t{expr}\n".format(n=name, expr=dax.replace("\n","\n\t\t\t")))
    return "\n".join(out)

(SM/"definition"/"tables"/"Offres.tmdl").write_text(table_tmdl("Offres",
  [("offer_id","int64"),("title","string"),("company","string"),("city","string"),("sector","string"),("source","string"),("published_date","dateTime"),("duration_months","int64"),("source_url","string")], mexpr=m_offres), encoding="utf-8")
(SM/"definition"/"tables"/"Offres_Competences.tmdl").write_text(table_tmdl("Offres_Competences",
  [("offer_id","int64"),("skill","string")], mexpr=m_skills), encoding="utf-8")
cal_dax = ('CALENDAR(DATE(2026,4,1), DATE(2026,12,31))')
cal = table_tmdl("Calendrier", [("Date","dateTime"),("Annee","int64"),("Mois","int64"),("NomMois","string")], dax=cal_dax)
cal += """
	column Annee
		dataType: int64
		summarizeBy: none
		sourceColumn: Annee
		annotation PBI_FormatHint = {"isGeneralNumber":true}
"""
(SM/"definition"/"tables"/"Calendrier.tmdl").write_text(cal, encoding="utf-8")

measures = [
 ("Nb Offres", "COUNTROWS(Offres)", "0"),
 ("Nb Entreprises", "DISTINCTCOUNT(Offres[company])", "0"),
 ("Nb Villes", "DISTINCTCOUNT(Offres[city])", "0"),
 ("Nb Competences Distinctes", "DISTINCTCOUNT(Offres_Competences[skill])", "0"),
 ("Part Casablanca", 'DIVIDE(CALCULATE([Nb Offres], Offres[city] = "Casablanca"), [Nb Offres])', "0.0%"),
 ("Offres Data et IA", 'CALCULATE([Nb Offres], Offres[sector] = "Data Science et Intelligence Artificielle")', "0"),
 ("Duree Moyenne (mois)", "AVERAGE(Offres[duration_months])", "0.0"),
 ("Offres Mois Precedent", "CALCULATE([Nb Offres], DATEADD(Calendrier[Date], -1, MONTH))", "0"),
 ("Evolution vs Mois Prec (%)", "DIVIDE([Nb Offres] - [Offres Mois Precedent], [Offres Mois Precedent])", "0.0%"),
]
mt = ["table _Mesures\n\tisHidden\n"]
for n, e, fmt in measures:
    mt.append(f"\tmeasure '{n}' =\n\t\t\t{e}\n\t\tformatString: {fmt}\n")
(SM/"definition"/"tables"/"_Mesures.tmdl").write_text("\n".join(mt), encoding="utf-8")

(SM/"definition"/"relationships.tmdl").write_text("""relationship rel_offres_competences
	fromColumn: Offres_Competences.offer_id
	toColumn: Offres.offer_id

relationship rel_calendrier_offres
	fromColumn: Offres.published_date
	toColumn: Calendrier.Date
""", encoding="utf-8")
(SM/"definition"/"model.tmdl").write_text("""model Model
	culture: fr-FR
	defaultPowerBIDataSourceVersion: powerBI_V3
	sourceQueryCulture: fr-FR

	ref table Offres
	ref table Offres_Competences
	ref table Calendrier
	ref table _Mesures
	ref relationship rel_offres_competences
	ref relationship rel_calendrier_offres

	annotation PBI_QueryOrder = ["Offres","Offres_Competences"]
""", encoding="utf-8")
(SM/"definition.pbism").write_text(json.dumps({"version":"4.2","settings":{}}), encoding="utf-8")
(SM/".platform").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/platform/platformProperties/1.0.0/schema.json","metadata":{"type":"SemanticModel","displayName":"TalentScope_Maroc"},"config":{"version":"2.0","logicalId":str(uuid.uuid4())}}), encoding="utf-8")

(PROJ/"TalentScope_Maroc.pbip").write_text(json.dumps({"version":"1.0","artifacts":[{"path":"TalentScope_Maroc.SemanticModel"},{"path":"TalentScope_Maroc.Report"}]}), encoding="utf-8")
(RP/".platform").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/platform/platformProperties/1.0.0/schema.json","metadata":{"type":"Report","displayName":"TalentScope_Maroc"},"config":{"version":"2.0","logicalId":str(uuid.uuid4())}}), encoding="utf-8")
(RP/"definition.pbir").write_text(json.dumps({"version":"4.0","datasetReference":{"byPath":{"path":"../TalentScope_Maroc.SemanticModel"}}}), encoding="utf-8")
pages = [("vueEnsemble","Vue d'ensemble"),("competences","Compétences"),("entreprises","Entreprises et Secteurs")]
(RP/"definition"/"pages"/"pages.json").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.0.0/schema.json","pageOrder":[p[0] for p in pages],"activePageName":pages[0][0]}), encoding="utf-8")
for pid, label in pages:
    pd = RP/"definition"/"pages"/pid; pd.mkdir(exist_ok=True)
    (pd/"page.json").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.0.0/schema.json","name":pid,"displayName":label,"height":720,"width":1280,"displayOption":"FitToPage"}), encoding="utf-8")
(RP/"definition"/"report.json").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/3.0.0/schema.json","themeCollection":{"baseTheme":{"name":"CY24SU10","reportVersionAtImport":"5.61","type":"SharedResources"}}}), encoding="utf-8")
(RP/"definition"/"version.json").write_text(json.dumps({"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/versionMetadata/1.0.0/schema.json","version":"2.0.0"}), encoding="utf-8")
print("PBIP généré :", PROJ)
