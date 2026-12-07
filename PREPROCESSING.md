# TalentScope Maroc — Nettoyage & prétraitement (07/12/2026)

Source : API PFE Radar (production) — 1 364 offres, 989 lignes offre-compétence. Aucune offre supprimée.

## Villes : 47 valeurs brutes → 34
- Codes postaux retirés (ex. « Tangier-Médina 90040 », « Guéliz 40010 »).
- Variantes fusionnées : Tangier/Tangier, MA → Tanger ; Kenitra, MA → Kénitra ; Mohammedia + Préfecture de Mohammédia → Mohammédia ; Fkih Ben Salah + Al Fqih Ben Çalah → Fquih Ben Salah ; Morocco/Tout le Maroc → Maroc ; Remote → Télétravail.
- Quartiers rattachés à leur ville : Ain-Chock, Ain-Sebaa, Roches Noires, Mechouar → Casablanca ; Guéliz → Marrakech ; Préfecture d'Inezgane-Aït Melloul → Aït Melloul.
- Résultat : Casablanca 724, Tanger 125, Rabat 119, Marrakech 117, Maroc (national) 66, Agadir 45.

## Entreprises
- « Societe Generale » (17) fusionné dans « Société Générale » (31) → 48 offres.
- 27 noms vides → « Non précisé » ; « Entreprise » (104, annonces anonymes) → « Entreprise (anonyme) ».
- Espaces multiples normalisés. Aucun autre renommage (les noms de marque sont conservés tels quels).

## Compétences
- 51 compétences distinctes, déjà normalisées par l'extracteur PFE Radar ; dédoublonnage par (offre, compétence) : 989 → 989 lignes (aucun doublon).

## Dates & durées (conservées telles quelles, jamais inventées)
- 267 offres sans date de publication (ancien stock pfedaba) : laissées vides ; colonne dérivée `annee_mois` ajoutée pour les 1 097 autres.
- Durée renseignée pour 358 offres seulement : laissée vide ailleurs.

## Secteurs
- Valeurs nulles déjà remplacées par « Non précisé » à l'export (500 offres).
