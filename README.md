# TalentScope Maroc — Observatoire BI des stages PFE

Dashboard **Power BI** construit sur des données réelles : **1 364 offres de stage** collectées automatiquement par mon système *PFE Radar* (collecte quotidienne d'annonces publiques marocaines), nettoyées, modélisées et publiées sur Power BI Service.

## Résultats clés (snapshot du 07/12/2026)

- **1 364 offres** · **634 entreprises** · **34 villes**
- **Casablanca concentre 53 % des offres** (724), devant Tanger (125), Rabat (119) et Marrakech (117)
- Compétences les plus demandées : React (290), Excel (165), Python (82), Data Analysis (49), Power BI (34), SQL (32)
- Pic d'offres en novembre 2026 (734)

## Pipeline

1. **Extraction** — `scripts/export_data.py` : récupération des offres via l'API de PFE Radar (PostgreSQL / FastAPI, en production).
2. **Nettoyage** — `scripts/preprocess.py` (détail : `PREPROCESSING.md`) : villes normalisées (47 valeurs brutes → 34 : variantes fusionnées, codes postaux retirés, quartiers rattachés à leur ville), entreprises dédoublonnées (« Societe Generale » → « Société Générale », 48 offres), aucune ligne supprimée, dates manquantes conservées vides.
3. **Modélisation** — schéma en étoile : table de faits *Offres*, table pont *Offres_Competences*, table *Calendrier* ; relation plusieurs-à-un entre les compétences et les offres.
4. **Mesures DAX** — Nb Offres, Nb Entreprises, Nb Villes, Part Casablanca (%), Offres Data & IA, Durée Moyenne, Nb Compétences, évolution mensuelle.
5. **Rapport** — publié sur **Power BI Service** (page *Vue d'ensemble* : cartes KPI, offres par ville, offres par mois, filtre secteur) ; export PDF : `docs/TalentScope_Maroc.pdf`.

## Structure du dépôt

| Dossier / fichier | Contenu |
|---|---|
| `data/` | CSV bruts et nettoyés (offres + compétences) |
| `scripts/` | Extraction API, prétraitement, génération du projet PBIP |
| `pbip/` | Projet Power BI au format PBIP (modèle TMDL + rapport) — s'ouvre dans Power BI Desktop |
| `TalentScope_Data.xlsx` | Classeur source du modèle publié (tableaux Excel typés) |
| `PREPROCESSING.md` | Journal du nettoyage, avant/après |
| `GUIDE_VISUELS.md` | Spécification des visuels du rapport |
| `docs/` | Export PDF du rapport publié |

## Stack

Power BI (Power Query, DAX, Power BI Service) · Python (extraction, nettoyage) · API REST / PostgreSQL (source PFE Radar) · Excel

## Périmètre des données

Offres de stage publiques collectées au Maroc (sources : stagiaires.ma, pfedaba.ma). Snapshot du 7 décembre 2026 ; le système source continue de collecter chaque jour.
