---
title: Relationship Graph — Chemins de Navigation Éprouvés
created: 2026-06-05
updated: 2026-06-05
type: meta
tags: [meta, navigation, cache]
confidence: medium
---

# Relationship Graph — Chemins de Navigation Éprouvés

> Cache des connexions entre entités qui ont prouvé leur valeur pour la production d'insights bancaires.
> Mis à jour automatiquement par le cron d'analyse des discussions.
> **Ne pas modifier manuellement.**

## Règles

- Un chemin est ajouté quand la **même connexion** est détectée dans **2 discussions distinctes**
- Un chemin est supprimé quand les informations qui le justifient sont directement intégrées dans les pages entités
- Utiliser ce fichier en début de passe insight pour gagner du temps de navigation

## Chemins éprouvés

*[Aucun chemin pour l'instant — premier run du cron à venir]*

## Format

```yaml
- id: amarillo-bouygues-ownership
  type: ownership-chain
  from: amarillo
  to: bouygues
  via: [equans]
  pattern: bottom-up
  angles_proved: [cautions, rcf-prefinancement, esg-linked]
  first_detected: YYYY-MM-DD
  last_detected: YYYY-MM-DD
  count: 2
  validated: true
  status: cached  # ou: integrated (quand intégré dans les pages entités)
```