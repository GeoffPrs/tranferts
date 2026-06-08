# Wiki Schema — CIB Client Knowledge Base

## Domain

Connaissance client pour banquier **CIB** (Corporate & Investment Banking). Couvre les grands comptes corporate français et européens — leur structure, leur situation financière, leur dette, leurs relations bancaires, leur industrie, leur stratégie, et les opportunités commerciales.

> **Principe fondateur :** Mieux vaut avoir un peu trop d'info que pas assez. L'exhaustivité prime. Ce wiki est l'outil de travail du senior banker — chaque détail peut faire la différence dans un pitch ou une analyse de crédit.

## Types de Tâches Wiki

Ce schéma est la **fiche mère** de toutes les opérations wiki. Il définit les 6 types de tâches et aiguille vers le skill Hermes approprié.

| N° | Tâche | Tu dis… | Skill à charger | Rôle |
|----|-------|---------|-----------------|------|
| 1 | 🟢 **Ingestion documents** | « Ingestion », « nouveaux docs », « prepared_docs » | `wiki_ingestion_doc` | Intégrer des documents dans le wiki (standard ou groupe/filiales) |
| 2 | 💬 **Flash info oral** | « Au fait… », « Pour info… », info spontanée | `wiki_flash_info` | Intégrer une info orale non sourcée de l'utilisateur |
| 3 | 🔵 **Wiki Query** | « Query », « question », « que sais-tu de… » | `wiki_querying` | Répondre à la question du banquier en utilisant UNIQUEMENT le contenu du wiki |
| 4 | 📝 **Query Capture** | *(automatique — en fin de session Query)* | `wiki_query_capture` | Capturer les découvertes / infos nouvelles issues d'une session Query |
| 5 | 💡 **Insight Detection** | « Insight », « opportunités », « angles bancaires » | `wiki_find_insights` | Détecter des insights business par analyse transverse du wiki |
| 6 | ✅ **Lint** | « Lint », « audit », « vérification qualité » | `wiki_lint` | Contrôle qualité 2 niveaux (mécanique par script + sémantique par LLM) |

> ⚠️ **Règle ABSOLUE :** Quelle que soit la tâche, ce fichier **SCHEMA.md DOIT être chargé en premier** et rester en contexte pour toute la session. L'agent charge le skill correspondant à la tâche après avoir lu ce schéma.

De même pour le fichier index.md, il est la pour te permettre de naviguer le wiki à l'aide des summaries. Je veux que cette fiche index soit toujours chargée en ta mémoire.

## Règle Absolue — Sources Exclusivement

> ⚠️ **AUCUNE connaissance externe. RIEN que ce qui est dans les documents fournis.**
>
> - Toute information écrite dans le wiki DOIT être traçable dans une source déposée dans `raw/`
> - Interdiction d'utiliser la connaissance générale de l'IA (mémoire préexistante, données d'entraînement, culture générale)
> - Interdiction de compléter une information manquante par une supposition (« ça doit être X »)
> - Si une information est absente des sources, le champ reste vide ou marqué `*À compléter*`
> - Les synthèses et reformulations sont autorisées, mais uniquement à partir du contenu des sources ingérées
> - En cas de doute : s'abstenir. Ne pas écrire.

## Human-in-the-Loop — Staging Workflow

> ⚠️ **Toute création ou modification de page wiki passe par `_staging/` pour validation humaine.**

Le workflow est le suivant :

1. **Staging** : l'agent écrit les nouvelles pages ou modifications dans `wiki/_staging/` en respectant l'arborescence (ex: `_staging/entities/bouygues.md`)
2. **Diff** : l'agent présente un diff clair des changements proposés vs l'état actuel
3. **Validation** : l'utilisateur examine, demande des corrections, ou approuve
4. **Approbation** : une fois validé, l'agent déplace les fichiers de `_staging/` vers leur emplacement définitif, met à jour `index.md` et `log.md`
5. **Nettoyage** : `_staging/` est vidé après chaque cycle approuvé

> Règle : aucune modification directe des pages dans `entities/`, `executives/`, `financials/`, `deals/`, `industry/`, `relationships/` ou `queries/`. Tout passe par `_staging/`.

## Images dans les Sources

> ❌ **Ne jamais inclure les références d'images.** Les sources brutes (`raw/`) peuvent contenir des `![](_page_X_Picture_Y.jpeg)` ou `![](_page_Z_Figure_W.jpeg)` — ce sont des artéfacts de conversion PDF. Ces liens ne pointent vers rien d'utile. Les ignorer complètement dans les pages wiki.

## Conventions

- **Noms de fichiers :** lowercase, traits d'union, pas d'espaces (ex: `bouygues-telecom.md`, `iliad-free-mobile.md`)
- **Liens internes :** `[[wikilinks]]` format Obsidian — minimum 3 liens sortants par page
- **Dans les tableaux :** utiliser `[[ page\|Display ]]` avec le pipe échappé (`\|`) et des espaces autour. Le nom de page (à gauche du `|`) est en **minuscules avec tirets**, le display name (à droite) garde la casse naturelle
  (ex: `[[ martin-bouygues\|Martin Bouygues ]]` ✅, `[Martin Bouygues](martin-bouygues)` ❌)
- **Frontmatter YAML :** obligatoire sur TOUTE page du wiki (y compris `raw/`)
- **Mise à jour :** toujours bump `updated` quand on modifie une page
- **Enregistrement :** toute nouvelle page dans `index.md` ; toute action dans `log.md`
- **Immutabilité :** `raw/` n'est jamais modifié — les corrections vont dans les pages wiki

### Frontmatter — Pages wiki

```yaml
---
title: Nom de la Page
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | executive | financial-analysis | deal | industry-note | relationship | query | comparison | insight
tags: [de la taxonomie ci-dessous]
sources: [raw/annual-reports/nom-source.md, raw/news/nom-article.md]
confidence: high | medium | low
contested: true
contradictions: [page-conflit]
---
```

### Frontmatter — Sources brutes (raw/)

```yaml
---
source_url: https://...
retrieved: YYYY-MM-DD
type: annual-report | earnings-transcript | news | analyst-note | internal-note | rating-report | other
entity_ref: bouygues | iliad | orange  # ou autres entités couvertes
sha256: <hex digest du corps>
---
```

## Structure du Wiki

```
wiki/
├── SCHEMA.md                    # Ce fichier
├── index.md                     # Catalogue de toutes les pages
├── log.md                       # Journal chronologique (append-only)
├── raw/                         # SOURCES BRUTES — immuables
│   ├── annual-reports/          # Rapports annuels, URDs, DOCREF
│   ├── earnings/                # Transcripts de résultats, communiqués
│   ├── news/                    # Articles de presse financière
│   ├── analyst-notes/           # Notes d'analystes, ratings S&P/Moody's/Fitch
│   ├── internal/                # Notes de réunion, CMR, mémos internes
│   └── assets/                  # Images, graphiques, logos
├── entities/                    # ENTITIES — pages par entreprise cliente
├── executives/                  # Dirigeants, administrateurs, IR
├── financials/                  # Analyses financières détaillées
├── deals/                       # Transactions : loans, bonds, M&A, ECM, DCM
├── industry/                    # Contexte sectoriel, régulation, compétition
├── relationships/               # Relation banque-client (wallet, équipement)
├── insight/                     # INFÉRENCES — signaux, tendances, connexions détectées
├── queries/                     # Réponses d'analyses à conserver
├── discussions/                 # CAPTURE BRUTE — transcripts de sessions (HORS base de connaissance)
└── _meta/                       # MÉTA — caches de navigation, relationship graph (hors base de connaissance)
```

## Dossier discussions/ — Capture Brute de Sessions (HORS Base de Connaissance)

> ⚠️ **Le dossier `discussions/` n'est PAS une source de connaissance du wiki.**
> Il est **interdit** de l'utiliser pour répondre à des questions, générer des insights,
> ou ingérer des informations directement.

### Rôle

`discussions/` contient les **transcripts bruts de sessions** — newsflows donnés par l'utilisateur,
analyses produites, feedback, connexions détectées. Ces fiches sont la matière première
d'un **process cron périodique** qui :

1. Analyse les patterns transverses entre sessions
2. Détecte les connexions récurrentes (ex: Amarillo → Bouygues détecté 3 fois)
3. Propose des enrichissements des pages wiki via `_staging/`
4. Supprime des fiches les éléments une fois intégrés

### Règles absolues

1. **Jamais utilisé** pour répondre à une query ou générer un insight
2. **Jamais listé** dans `index.md` (n'apparaît pas dans le catalogue)
3. **Jamais inclus** dans les recherches `search_files` pendant une session wiki
4. **Accessible uniquement** par le cron d'analyse ou par l'utilisateur explicitement

### Cycle de vie d'une fiche discussion

```
Session utilisateur (Query / Insight)
  ↓
Fin de session détectée
  ↓
Je propose : « Je capture dans discussions/ ? »
  ↓
✅ OUI → wiki_query_capture crée discussions/YYYY-MM-DD_sujet.md
  ↓
            Tu lances le skill wiki_discussion_analysis
              ↓
            Je lis chaque fiche → je compare avec le wiki
              ↓
            Connexions déjà dans le wiki → prunées (nettoyées)
            Connexions absentes + récurrentes (2+) → proposition _staging/ (bidirectionnel)
            Connexions absentes + uniques + non structurantes → prunées
            Infos nouvelles → directement proposées dans _staging/
            Infos trop vagues / non pertinentes → prunées
              ↓
            Cache _meta/relationship-graph.md mis à jour
              ↓
            Tu valides les propositions dans _staging/
              ↓
            Déploiement dans les pages wiki
              ↓
            Fiches vides → proposées à la suppression
            

❌ NON → rien n'est capturé, la session est perdue pour le cron
```

### Structure d'une fiche discussion

```markdown
---
session: YYYYMMDD_HHMMSS_id
title: Discussion — <sujet>
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: discussion
tags: [discussion, <entité>]
status: pending
---

# Discussion — <sujet>

## Source
<newsflow original de l'utilisateur, texte intégral>

## Messages utilisateur
<messages clés de l'utilisateur — questions, corrections, feedback>

## Analyse produite
<analyse insight, réponse query, etc. — le livrable final>

## Pages lues
- [[entities/xxx]]
- [[entities/yyy]]

## Connexions détectées
- type: ownership
  from: amarillo
  to: bouygues
  via: [equans]
  confidence: high
  first_detected: 2026-05-25
  last_detected: 2026-06-05
  count: 2

## Feedback utilisateur
- "bon insight, angles pertinents"
- "l'angle ESG-linked était prématuré"

## Infos nouvelles
- entity: amarillo
  field: contrat-450m-allemagne-ia-robotique
  source: newsflow-utilisateur
  confidence: medium
```

## Dossier _meta/ — Caches et Métadonnées (HORS Base de Connaissance)

> ⚠️ **Le dossier `_meta/` ne fait pas partie de la base de connaissance.**
> Il contient des caches de navigation et des métadonnées techniques.

- `_meta/relationship-graph.md` — cache des chemins de navigation éprouvés (axe 1b)
- Utilisé en début de passe insight pour accélérer la navigation
- Mis à jour automatiquement par le skill `wiki_discussion_analysis`

## Analyse des discussions — wiki_discussion_analysis

Le skill `wiki_discussion_analysis` guide l'agent (moi) dans l'analyse pas à pas des fiches `discussions/`.

**Pas de script.** L'agent lit chaque fiche, compare sémantiquement avec les pages wiki,
et rédige les propositions d'enrichissement dans `_staging/`.

```bash
# Lancer l'analyse
→ Charger le skill wiki_discussion_analysis
→ L'agent fait tout le travail (lecture, comparaison, staging, nettoyage)
```

L'agent présente un récap complet à la fin. Les propositions sont dans `_staging/`
et doivent être validées avant déploiement.

Tout tag utilisé DOIT être dans cette liste. Si un nouveau tag est nécessaire,
l'ajouter ici AVANT de l'utiliser.

### Par type d'entité
- `entity`, `executive`, `financial-analysis`, `deal`, `industry-note`, `relationship`, `query`, `comparison`, `insight`, `discussion`, `meta`

### Par secteur d'activité
- `telecoms`, `construction`, `media`, `technology`, `infrastructure`, `energy`, `real-estate`, `industry`

### Par métier CIB
- `lending`, `bond`, `M&A`, `ECM`, `DCM`, `structured-finance`, `project-finance`, `trade-finance`, `cash-management`, `hedging`, `securitization`, `advisory`

### Par thématique financière
- `ratings`, `covenants`, `leverage`, `liquidity`, `refinancing`, `maturities`, `dividends`, `buybacks`, `capex`, `FCF`, `EBITDA`, `revenue-breakdown`, `geography`

### Par risque
- `credit-risk`, `regulatory`, `competition`, `ESG`, `FX-risk`, `political-risk`, `concentration-risk`

### Par statut
- `active`, `pending`, `completed`, `archived`, `opportunity`, `warning`, `strength`, `weakness`

## Pages Entité (entities/) — Le Cœur du Wiki

Chaque groupe/client a une page principale exhaustive. Structure recommandée :

### 1. En-tête & Identité
- Nom légal, siège social, ISIN, ticker, secteur(s)
- Actionnariat (flottant, noyau dur, État)

### 2. Structure du Groupe
- Organigramme des filiales (% de détention)
- Principales participations

### 3. Gouvernance
- Conseil d'administration (composition, mandats)
- COMEX / CODIR
- Direction financière et Relations Investisseurs

### 4. Performance Financière
- Chiffre d'affaires par division/géographie (N-3 à N)
- EBITDA / EBIT / ROCE par division
- FCF, Capex, politique de dividende

### 5. Structure de Dette & Notation
- Dette nette, leverage ratio
- Rating S&P / Moody's / Fitch (avec outlook)
- Maturités (bonds, loans)
- Covenants financiers
- Lignes de crédit disponibles

### 6. Relation Bancaire
- Équipement produit par banque
- Wallet total estimé
- Mandats en cours
- Notre position vs. compétition

### 7. Actualité Récente
- Faits marquants (M&A, refinancing, etc.)
- Prochains catalyseurs

### 8. Opportunités & Risques
- Upside commercial
- Sujets de vigilance

### 9. Sources
- Liste des sources utilisées pour chaque section

> **Seuil de création :** Un client en portefeuille ou en target = une page entité. Pas de page pour une simple mention dans un article.

## Pages Executives (executives/)

Une page par dirigeant clé. Inclut :
- Fonction, âge, mandats en cours et passés
- Rémunération (fixe, variable, LTIP)
- Relations bancaires historiques
- Liens vers `[[entity-page]]`

> **Seuil :** Dirigeants, Administrateurs, Directeurs Financiers, IR. Pas les managers intermédiaires.

## Pages Financials (financials/)

Analyses financières transverses. Inclut :
- Modèle DCF ou sum-of-the-parts
- Ratios de crédit (Dette nette/EBITDA, ICR, FFO/Dette)
- Comparaisons avec les pairs
- Structure de maturité synthétique

## Pages Deals (deals/)

Une page par transaction significative. Inclut :
- Type (loan, bond, M&A, ECM, DCM, hedging)
- Taille, date, pricing/spread
- Rôle de la banque (arranger, MLA, bookrunner)
- Syndication, souscription
- Liens vers `[[entity-page]]`, `[[executive-page]]`

> **Seuil :** transactions > 50M€ ou toute transaction impliquant une relation stratégique. Créer même si on a perdu le deal.

## Pages Industry (industry/)

Contexte sectoriel. Inclut :
- Dynamiques du marché (taille, croissance, consolidation)
- Régulation (ARCEP, CRE, Autorité des Marchés Fin.)
- Positionnement compétitif
- Tendances (transformation digitale, ESG, etc.)

## Pages Insight (insight/) — INFÉRENCES & SIGNAUX

Les pages insight documentent les **connexions, tendances et opportunités** détectées par l'analyse transverse du wiki. Ce sont des **inférences** — pas des faits bruts. Toujours marquées comme telles.

### Règles absolues

1. **Toute affirmation dans une page insight doit être traçable** vers une page wiki existante via wikilinks `[[page]]`
2. **Jamais de connaissance externe** — l'insight vient du croisement de pages wiki, pas d'une culture générale
3. **Frontmatter obligatoire** avec `type: insight`
4. **Marquer `confidence`** selon la robustesse du signal : `high` (multiples sources convergentes), `medium` (tendance émergente), `low` (signal faible, spéculatif)
5. **Ne pas noyer** — un insight par page, ciblé, actionnable pour un banquier

### Frontmatter — Pages insight

```yaml
---
title: Titre Actionnable de l'Insight
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: insight
tags: [insight, secteur, thematique]
sources:
  - [[entities/entite-a]]
  - [[entities/entite-b]]
  - [[industry/secteur]]
confidence: high | medium | low
status: active | monitoring | deprecating | archived
---
```

### Structure recommandée

```markdown
# Titre Actionnable (ex: « Bouygues Telecom M&A — Fenêtre 2026 »)

## Signal
Quel est le signal détecté ? Une phrase.

## Contexte
Pages wiki concernées, wikilinks, citation des données pertinentes.

## Inférence
Pourquoi ce signal est intéressant pour un banquier CIB.

## Opportunité Banking
Quel produit / mandat / approche commerciale découle de cette inférence.

## Suivi
- Prochaine vérification : YYYY-MM-DD
- Événement déclencheur de dépréciation : [quoi]
```

### Workflow de dépréciation

| `status` | Signification |
|---|---|
| `active` | Insight valide, opportunité en cours |
| `monitoring` | Signal faible à surveiller |
| `deprecating` | Nouvelle info contredit ou rend l'insight obsolète |
| `archived` | Plus pertinent, conservé pour mémoire |

Quand un insight devient obsolète : passer `status: archived`, ajouter une note en haut de page *« Déprécié le YYYY-MM-DD : [raison] »*, le retirer de `index.md`, le noter dans `log.md`.

### Format de sortie d'une passe insight

```markdown
## Passe Insight — YYYY-MM-DD

### 🔍 Insights détectés
1. [titre] — pages concernées, confiance
2. [titre] — pages concernées, confiance

### 📡 Signaux faibles (monitoring)
- [signal] — à vérifier à la prochaine ingestion

### ♻️ Insights dépréciés
- [titre] → archivé : [raison]

### 📊 Stats
- Pages wiki parcourues : N
- Insights créés : N
- Insights archivés : N
- Pages `insight/` totales : N
```

## Pages Relationships (relationships/)

Une page synthétique par relation banque-client. Inclut :
- Produits en place (RCF, Term Loan, Bonds, Cash Management, Hedging, Trade Finance, Advisory)
- Wallet estimé par produit et total
- Historique des mandats
- Contacts clés
- Notre position vs. compétition (gains, pertes, parts)

## Page Thresholds — Règles de Création

| Type de page | Seuil de création |
|---|---|
| **Entity** | Client en portefeuille ou dans le top 500 corporates |
| **Executive** | Dirigeant exécutif, Admin. ref., DAF, IR, Treasurer |
| **Financial** | Analyse approfondie d'une thématique (dette, FCF, etc.) |
| **Deal** | Transaction > 50M€ ou revêtant un intérêt stratégique |
| **Industry** | Secteur couvert par 2+ clients ou jugé prioritaire |
| **Relationship** | Toute relation avec équipement produit existant |
| **Insight** | Toute inference transverse detectee par le workflow insight |
| **Query** | Analyse ayant necessite 5+ sources a croiser |

**NE PAS créer** de page pour :
- Mentions passagères dans un article
- Rumeurs non confirmées
- Information banale trouvable rapidement ailleurs (sauf si utile pour l'analyse)

## Politique de Mise à Jour

Quand une nouvelle source contredit une information existante :

1. **Vérifier les dates** — la source la plus récente prévaut généralement
2. **Si contradiction réelle** : noter les deux positions avec dates et sources
3. **Marquer en frontmatter** : `contested: true`, `contradictions: [page-name]`
4. **Signaler dans le log** et préparer un rapport pour l'utilisateur

## Split et Archivage

- **Split :** Quand une page dépasse ~300 lignes, scinder en sous-pages avec liens croisés
- **Archive :** Quand l'info est totalement obsolète → déplacer dans `_archive/` en conservant le chemin relatif, retirer de `index.md`, noter dans `log.md`, mettre à jour les pages qui y référaient

## Marqueurs de Provenance

Sur les pages qui synthétisent 3+ sources, ajouter `^[raw/annual-reports/xxx.md]` en fin de paragraphe
dont l'affirmation vient d'une source spécifique. Cela permet au lecteur de tracer chaque
affirmation sans re-lire toute la source brute.

## Qualité et Confiance

| Niveau | Signification |
|---|---|
| `high` | Confirmé par 2+ sources indépendantes, ou source officielle fiable |
| `medium` | Une seule source fiable, ou multiple mais avec ambiguïté |
| `low` | Rumeur, calcul estimé, source non vérifiée, forward-looking |

Pour les sujets à débat, mettre `contested: true` et lister les pages en conflit.

## Recherche et Navigation

```bash
# Trouver des pages par contenu
search_files "mot-clé" path="$WIKI" file_glob="*.md"

# Trouver par tag
search_files "tags:.*telecoms" path="$WIKI" file_glob="*.md"

# Activité récente
read_file "$WIKI/log.md" offset=<dernières 30 lignes>
```

Le fichier `index.md` sert de point d'entrée principal — le lire en premier avant toute opération.

## Lint — Audit du Wiki (à la demande)

Lancer un lint périodiquement pour maintenir la santé du wiki. L'utilisateur demande explicitement — pas d'auto-lint.

### Vérifications

1. **Contradictions** — chercher des affirmations contradictoires entre pages (ex: dette nette différente dans entities/ vs financials/). Utiliser `search_files` pour trouver les doublons. Si trouvé : marquer `contested: true` sur les pages concernées, noter les deux versions avec dates et sources.

2. **Pages orphelines** — pour chaque page dans `entities/`, `executives/`, `financials/`, `deals/`, `industry/`, `relationships/`, `queries/`, vérifier qu'elle a au moins un `[[wikilink]]` entrant depuis une autre page. Les pages avec 0 liens entrants sont orphelines.

3. **Stale data** — comparer les dates `updated` en frontmatter avec les dates des sources les plus récentes dans `raw/`. Si une source plus récente contredit une page qui n'a pas été mise à jour, le signaler.

4. **Pages manquantes** — parcourir `raw/` et `prepared_docs/` pour identifier les entités, dirigeants ou concepts mentionnés dans les sources mais qui n'ont pas de page wiki dédiée. Suggérer la création.

5. **Liens cassés** — pour chaque page wiki, vérifier que tous les `[[wikilinks]]` pointent vers des fichiers qui existent réellement. Signaler les dead links.

6. **Frontmatter mal formé** — vérifier que chaque page wiki a tous les champs obligatoires : `title`, `created`, `updated`, `type`, `tags`, `sources`, `confidence`.

7. **Wikilinks manquants** — pour chaque page, vérifier que tout nom d'entité, dirigeant, deal, ou concept qui a une page dédiée dans l'index est bien lié via `[[wikilink]]`. Si une page mentionne "Equans" sans `[[equans]]` ou "Colas" sans `[[colas]]`, c'est un wikilink manquant. Exception : les répétitions en contigu (un wikilink par concept suffit par page, pas besoin de linker chaque occurrence).

### Format de sortie

```markdown
## Résultat du Lint — YYYY-MM-DD

### ✅ Pages OK
- entities/iliad.md — 3 liens entrants, frontmatter complet

### ⚠️ Problèmes
1. **Contradiction** — entities/bouygues.md vs raw/annual-reports/bouygues_strat_groupe.md — dette nette 3.2Md vs 2.8Md
2. **Orpheline** — entities/play-pologne.md — 0 liens entrants
3. **Stale** — entities/bouygues.md — pas mis à jour depuis 2026-05-26, 3 sources plus récentes

### 💡 Suggestions
- Créer une page industry/telecoms-france.md (mentionné dans 3 sources)
- Chercher les ratings S&P à jour
```

### Règle

Le lint est **read-only** — il ne modifie rien. Les corrections proposées passent par le workflow staging (raw/ → _staging/ → diff → approbation → déploiement).

## Obsidian Integration

Le wiki est conçu pour fonctionner comme un vault Obsidian :

- `[[wikilinks]]` → cliquables dans Obsidian
- YAML frontmatter → requêtable via Dataview (`TABLE tags FROM "entities"`)
- Graph View → visualisation du réseau de connaissance
- Dossier `raw/assets/` → images et fichiers attachés

**Configuration recommandée :**
- Attachment folder → `raw/assets/`
- Enable Wikilinks ✓
- Plugin Dataview installé
- Plugin Graph View (intégré)
