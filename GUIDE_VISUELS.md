# TalentScope Maroc — Guide des visuels (à faire dans Power BI Desktop)

Le modèle (données, relations, mesures DAX) est déjà construit dans le projet PBIP.
Il reste à poser les visuels : ~30 minutes de glisser-déposer, page par page.

## Ouverture
1. Ouvrir `pbip/TalentScope_Maroc.pbip` avec Power BI Desktop.
2. Si une erreur apparaît sur une page ou un visuel, la noter et la signaler — le modèle, lui, doit charger : 1 364 offres.
3. Enregistrer sous : `TalentScope_Maroc.pbix`.

## Page 1 — Vue d'ensemble
| Visuel | Type | Champs |
|---|---|---|
| Carte KPI | Carte | `_Mesures` → **Nb Offres** (1 364) |
| Carte KPI | Carte | **Nb Entreprises** |
| Carte KPI | Carte | **Nb Villes** |
| Carte KPI | Carte | **Part Casablanca** (%) |
| Offres par ville | Barres horizontales | Axe : `Offres[city]` · Valeurs : **Nb Offres** · tri décroissant |
| Offres par mois | Courbe | Axe : `Calendrier[AnneeMois]` · Valeurs : **Nb Offres** |
| Filtre secteur | Segment | `Offres[sector]` |
| Filtre source | Segment | `Offres[source]` |

## Page 2 — Compétences
| Visuel | Type | Champs |
|---|---|---|
| Top compétences | Barres horizontales | Axe : `Offres_Competences[skill]` · Valeurs : **Nb Offres** · filtre Top N = 15 |
| Compétences × ville | Matrice | Lignes : `skill` · Colonnes : `Offres[city]` · Valeurs : **Nb Offres** |
| Filtre ville | Segment | `Offres[city]` |

## Page 3 — Entreprises et Secteurs
| Visuel | Type | Champs |
|---|---|---|
| Top recruteurs | Barres horizontales | Axe : `Offres[company]` · Valeurs : **Nb Offres** · Top N = 15 |
| Offres par secteur | Anneau (donut) | Légende : `Offres[sector]` · Valeurs : **Nb Offres** |
| Offres Data & IA | Carte | **Offres Data et IA** |
| Durée moyenne | Carte | **Duree Moyenne (mois)** |
| Dernières offres | Table | `title`, `company`, `city`, `published_date` · tri date décroissante |

## Finitions
- Titre de page 1 : « TalentScope Maroc — Observatoire des stages PFE ».
- Thème : couleurs sobres (bleu foncé + une couleur d'accent).
- Exporter 1 capture PNG par page (Affichage → capture, ou simple capture d'écran propre) pour le portfolio.
