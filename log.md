# Wiki Log

> Journal chronologique de toutes les actions sur le wiki. Append-only.
> Format : `## [YYYY-MM-DD] action | sujet`
> Actions : ingest, update, query, lint, create, archive, delete

## [2026-05-26] create | Wiki initialisé — CIB Client Knowledge Base

- Domain : Connaissance client CIB — Bouygues, Iliad, Orange
- Structure créée : SCHEMA.md, index.md, log.md
- Entités initiales créées : bouygues.md, iliad.md, orange.md (squelettes)

## [2026-05-26] ingest | Iliad — URD 2025 (6 fichiers sources)

- **Sources ingérées :**
  - `raw/annual-reports/iliad_urd_2025_presentation.md` (29KB) — Présentation Groupe, chiffres clés 2025
  - `raw/annual-reports/iliad_urd_2025_organisation.md` (3.6KB) — Structure capitalistique, gouvernance Maya
  - `raw/annual-reports/iliad_urd_2025_activites.md` (42KB) — Activités détaillées France/Italie/Pologne
  - `raw/annual-reports/iliad_urd_2025_strategie.md` (44KB) — Marchés, avantages concurrentiels, stratégie, R&D
  - `raw/annual-reports/iliad_urd_2025_gouvernance.md` (15KB) — Conseil d'administration, comités
  - `raw/annual-reports/iliad_urd_2025_risques.md` (84KB) — Cartographie des risques

- **Pages mises à jour :**
  - `entities/iliad.md` — mise à jour complète (356 lignes, exhaustive) : identité, structure, gouvernance, performance financière, dette, activités par pays, stratégie, risques, fréquences, opportunités
  - `executives/xavier-niel.md` — nouvelle page (Xavier Niel, Président du CA)
  - `executives/thomas-reynaud.md` — nouvelle page (Thomas Reynaud, DG)

- **Pages créées :** 3 (1 entity enrichie, 2 executives)
- **Prochaines étapes suggérées :** ingérer Bouygues, ingérer Orange, créer pages industry (télécoms France)

## [2026-05-26] fix | Correction connaissance externe — SCHEMA + iliad + xavier-niel

- **SCHEMA.md** — ajout d'une règle absolue : **AUCUNE connaissance externe, uniquement les documents fournis**
- **entities/iliad.md** — en-tête purgé de tout commentaire externe (« challenger », « disruptifs »), remplacé par des faits sourcés uniquement
- **executives/xavier-niel.md** — supprimé : référence à NJJ Capital (connaissance générale), co-fondateur Kyutai (non documenté individuellement), liens [[kyutai]] et [[free]] (non sourcés pour cette page)

## [2026-05-26] fix | Nettoyage iliad.md — adresse, ticker, ISIN (connaissance externe)

- **entities/iliad.md** — supprimé 3 champs non sourcés : Siège (16 rue Ville l'Évêque), Ancien ticker (ILD), ISIN (FR0004035913). Ces informations ne figurent dans aucun des 6 fichiers URD fournis.

## [2026-05-26] deploy | Iliad — déploiement de la fiche complète

- **entities/iliad.md** — déployée depuis `_staging/` après validation. 339 lignes, 12 sections, toutes sourcées aux 6 fichiers URD. Zéro connaissance externe.
- **index.md** — mise à jour : count à 3, descriptions nettoyées, executives marqués « à reconstruire »
- **Prochaine étape :** Bouygues (7 sources dans raw/)

## [2026-05-26] deploy | Filiales Iliad — 8 pages déployées

- **Déployé depuis `_staging/` après validation :**
  - `entities/iliad.md` — allégée en page holding : supprimé les sections redondantes (activités par pays, innovation, fréquences)
  - `entities/free.md` — Free France (offres, réseau, distribution)
  - `entities/iliad-italia.md` — iliad Italia (mobile + fibre)
  - `entities/play-pologne.md` — Play Pologne (mobile + fixe convergent)
  - `entities/scaleway.md` — Cloud & IA du Groupe
  - `entities/opcore.md` — Datacenters (50% InfraVia)
  - `entities/pso.md` — PŚO (fibre open access Pologne)
  - `entities/zefiro-net.md` — Zefiro Net (RAN sharing Italie)
  - `entities/kyutai.md` — Laboratoire de recherche IA
- **index.md** — mise à jour (11 pages)
- **Prochaine étape :** Bouygues (7 sources dans raw/)## [2026-05-27] ingest | Bouygues — Rapport Intégré 2025 Gouvernance

- **Source ingérée :** `raw/annual-reports/bouygues_rapport_integré_gouvernance.md` (8.7KB) — Composition CA, COMEX, dirigeants Métiers, comités spécialisés
- **Pages créées :**
  - `entities/bouygues.md` — enrichie avec section Gouvernance complète (CA, COMEX, dirigeants Métiers, comités, évolutions)
  - `executives/martin-bouygues.md` — Martin Bouygues, Président du CA
  - `executives/olivier-roussat.md` — Olivier Roussat, Directeur général
  - `executives/stephane-stoll.md` — Stéphane Stoll, DGA et Directeur financier
- **Pages mises à jour :** 0
- **Prochaine étape :** Ingérer les autres sources Bouygues (strat_groupe, strat_construction, strat_telecoms, strat_tf1, strat_equans)

## [2026-05-27] deploy | Bouygues — 6 filiales + holding enrichie

- **Sources ingérées dans raw/annual-reports/** (6 fichiers) :
  - `bouygues_rapport_integré_strat_groupe.md` — Stratégie Groupe, macro-tendances, modèle d'affaires, risques
  - `bouygues_rapport_integré_filiales.md` — Présentation des 6 filiales (CA, ROCA, effectifs)
  - `bouygues_rapport_integré_strat_telecoms.md` — Stratégie Bouygues Telecom
  - `bouygues_rapport_integré_strat_tf1.md` — Stratégie TF1
  - `bouygues_rapport_integré_strat_construction.md` — Stratégies Colas, Bouygues Construction, Bouygues Immobilier
  - `bouygues_rapport_integré_strat_equans.md` — Stratégie Equans

- **Pages créées (6) :**
  - `entities/bouygues-telecom.md` — Bouygues Telecom (CA 8,1 Md€, 24M clients, B.iG, Pure Fibre)
  - `entities/tf1.md` — TF1 (CA 2,3 Md€, 30,9% PDM 25-49, TF1+)
  - `entities/colas.md` — Colas (CA 16 Md€, 50+ pays, Nexstone 2025)
  - `entities/bouygues-construction.md` — Bouygues Construction (CA 10,6 Md€, Sizewell C)
  - `entities/bouygues-immobilier.md` — Bouygues Immobilier (CA 1,4 Md€, 32 agences)
  - `entities/equans.md` — Equans (CA 18,7 Md€, 80K employés, Carbon Shift)

- **Pages mises à jour :**
  - `entities/bouygues.md` — enrichie : Identité, Structure (wikilinks vers filiales), Macro-tendances, Stratégie Groupe, Performance Financière, Dette & Notation, Cartographie des Risques, Actualité, Opportunités & Risques

- **Pages dans wiki :** 14 → 20
- **Prochaine étape :** ingérer Orange

## [2026-05-28] deploy | Orange — holding + 5 filiales (URD 2025)

- **Sources ingérées dans raw/annual-reports/** (6 fichiers) :
  - `orange_2025_business_model_strat.md` — Business model, marché (1.2.1-1.2.3), stratégie Trust the future, objectifs 2028
  - `orange_2025_significant_events.md` — Faits marquants 2025 (gouvernance, partenariats IA/satellite, réseau, innovation)
  - `orange_2025_operating_france.md` — Orange France (marché, offres, réseau, distribution, Orange Concessions)
  - `orange_2025_operating_business_totem.md` — Orange Business (B2B, Cyberdefense, DD&S) & TOTEM
  - `orange_2025_operating_europe1.md` — Europe (Pologne, Belgique, Luxembourg, Roumanie, Slovaquie, Moldavie, Espagne)
  - `orange_2025_operating_europe2.md` — Afrique & Moyen-Orient (Sonatel, Côte d'Ivoire, Egypte, Maroc, Jordanie, etc., Orange Money)

- **Pages créées (6) :**
  - `entities/orange.md` — Orange SA : holding (identité, structure 7 segments, ExCom, stratégie Trust the future, objectifs 2028, performance financière, dette, 7 opportunités, 9 risques, ESG, 15 faits marquants) — 16 KB, 0 connaissance externe
  - `entities/orange-france.md` — Orange France (leader fixe/mobile, 10,4M fibre, 571 magasins, Orange Concessions)
  - `entities/orange-business.md` — Orange Business (B2B, 1,3 Md€ Cyberdefense, 4 SVP, DD&S Défense, Mistral AI, OpenAI)
  - `entities/totem.md` — TOTEM (26 883 sites, tenancy 1,46, 5G A2A, GNSS, engagements RSE)
  - `entities/orange-polska.md` — Orange Polska (50,67%, leader fixe/mobile, Światłowód Inwestycje, Nexera)
  - `entities/orange-afrique-moyen-orient.md` — Afrique & Moyen-Orient (18 pays, Orange Money 47M users, Max it 23M actifs)

- **Pages dans wiki :** 20 → 26

## [2026-05-28] deploy | Iliad enrichi + 18 pages executives (Bouygues, Orange, Iliad)

- **Entities :**
  - `entities/iliad.md` — enrichie : ajout sections Dette & Notation (endettement net 9 430 M€, ratio 2,3x) et Opportunités & Risques (développement externe Pologne/ITrust, croissance interne)

- **Executives créées (18) :**
  - **Bouygues (12) :** Pascal Minault, Edward Bouygues, Jean-Manuel Soussan, Pierre Vanstoflegatte, Pierre-Éric Saint-André, Emmanuel Desmaizières, Jérôme Stubler, Benoît Torloting, Rodolphe Belmer, Marie-Luce Godinot, Maylis Çarçabal, Didier Casas
  - **Orange (3) :** Jérôme Hénique (CEO Orange France), Yasser Shaker (CEO Orange MEA), Guillaume Poupard (Group Chief Trust Officer)
  - **Iliad (3) :** Xavier Niel (Président CA), Thomas Reynaud (DG), Maxime Lombardini (VP CA)

- **Sources :** `raw/annual-reports/iliad_urd_2025_presentation.md`, `iliad_urd_2025_strategie.md`, `iliad_urd_2025_gouvernance.md`, `bouygues_rapport_integré_gouvernance.md`, `orange_2025_significant_events.md`
- **Pages dans wiki :** 26 → 44

## [2026-05-28] update | Liens (pair) retirés + fiche secteur Télécoms créée

- **Fiche secteur créée :** `industry/telecoms.md` — couvre France, Pologne, Italie & Afrique-MO. Parts de marché, régulation, convergence, consolidation. Sourcée depuis iliad URD 2025, Orange URD 2025, Bouygues RI 2025.
- **Entités modifiées (12) :** free, play-pologne, iliad, iliad-italia, zefiro-net, bouygues-telecom, orange, orange-france, orange-polska, orange-afrique-moyen-orient, orange-business, totem
  - Liens `(pair)` supprimés de free.md et play-pologne.md
  - Toutes les entités télécoms lient désormais vers `[[industry/telecoms|Secteur Télécoms]]`
- **Pages dans wiki :** 44 → 45

## [2026-05-29] create | Fiche Pascaline de Dreuzy, administratrice Bouygues

- **Nouvelle page créée :** `executives/pascaline-de-dreuzy.md` — Administratrice de Bouygues SA, membre du Comité d'audit, Présidente du Comité gouvernance/sélection/rémunérations
- **Source :** `raw/annual-reports/bouygues_rapport_integré_gouvernance.md`
- **Index mis à jour :** ajout sous Bouygues / Executives
- **Pages dans wiki :** 45 → 46

## [2026-05-29] deploy | Altice France deal + wikilinks corrigés

- **Nouvelle page deal :** `deals/altice-france.md` — Offre conjointe Orange / Bouygues Telecom / Free-iliad pour l'acquisition d'une partie des actifs d'Altice France (M&A, offre non-contraignante, en cours). Sources : `orange_2025_significant_events.md`, `bouygues_rapport_integré_strat_groupe.md`
- **Wikilinks corrigés (13 fichiers) :** `[[industry/telecoms]]` → `[[telecoms]]` dans toutes les pages entités et index.md (le chemin complet n'est pas nécessaire, Obsidian résout le stem)
- **bouygues.md** — ajout du wikilink `[[telecoms|Secteur Télécoms]]` (page holding sans aucun wikilink auparavant)
- **Rapport d'analyse :** `Saved_answers/analysis-liens-2026-05-29.md` — lint + liens inter-entités (Orange, Bouygues, Iliad)
- **Pages dans wiki :** 47 → 48


- **Source créée :** `raw/news/flash-amarillo-equans.md` — flash info transmis par l'utilisateur
- **Nouvelle page :** `entities/amarillo.md` — Amarillo, filiale Equans en Espagne, multi-services techniques mobiles
- **Page mise à jour :** `entities/equans.md` — ajout section Structure du Groupe/Filiales avec Amarillo, mention expansion internationale
- **index.md** — ajout Amarillo sous Entities
- **Pages dans wiki :** 46 → 47

## [2026-06-04] insight | Workflow insight lancé — 5 pages créées + skill cib-wiki-insight

- **SCHEMA.md** — ajout type `insight`, dossier `insight/`, frontmatter dédié, workflow de dépréciation
- **Skill créé :** `cib-wiki-insight` — workflow indépendant de détection de connexions et opportunités bancaires
- **Pages insight créées (5, dans `_staging/insight/`) :**
  - `altice-france-bridge-financing.md` — Bridge financing Altice France (actif, high)
  - `bouygues-telecom-consolidation-scenarios.md` — Bouygues Telecom #4 : scénarios consolidation (monitoring, medium)
  - `bouygues-data-centers-integration.md` — Data Centers : offre intégrée 3 filiales (monitoring, medium)
  - `equans-perform-recapitalisation.md` — Equans PERFORM : recap ESG-linked (monitoring, high)
  - `sizewell-c-nuclear-guarantees.md` — Sizewell C : cautionnement nucléaire (actif, high)
- **Pages dans wiki :** 48 → 53

## [2026-06-04] insight | Passe Orange + Iliad — 5 nouveaux insights

- **Pages parcourues :** orange, iliad, free, scaleway, orange-business, totem, orange-afrique-moyen-orient, iliad-italia, industry/telecoms, deals/altice-france
- **Insights crees (5, dans staging) :**
  - orange-masorange-acquisition-financing.md — MasOrange 4,25 MdE urgent (actif, high)
  - scaleway-orange-cloud-souverain.md — Scaleway vs Orange Business (monitoring, medium)
  - totem-partial-sale-orange.md — TOTEM : cession partielle (monitoring, medium)
  - iliad-italia-consolidation.md — Iliad Italia seul (monitoring, medium)
  - africa-gap-orange-iliad.md — Fosse Afrique Orange/Iliad (monitoring, low)
- **Pages dans wiki :** 53 → 58
