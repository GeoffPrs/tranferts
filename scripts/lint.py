#!/usr/bin/env python3
"""
Lint Agent — CIB Client Knowledge Wiki
Health-check automatisé du wiki.

Usage:
    python scripts/lint.py              # Rapport complet
    python scripts/lint.py --quick      # Vérifications rapides (orphelins, liens brisés, index)
    python scripts/lint.py --fix        # Tentatives de correction auto (orphelins, index)

Vérifications :
  1. Orphan pages        → pages sans lien entrant
  2. Broken wikilinks    → [[liens]] vers pages inexistantes
  3. Index completeness  → pages manquantes dans index.md
  4. Frontmatter         → champs requis manquants
  5. Stale content       → pages non mises à jour depuis 90+ jours
  6. Page size           → pages > 300 lignes
  7. Tag audit           → tags hors taxonomie
  8. Image links         → traces d'images PDF dans le wiki
  9. Log rotation        → log.md > 500 entrées ?
"""

import os
import re
import sys
import yaml
from datetime import datetime, timedelta
from pathlib import Path
from collections import defaultdict

WIKI_DIR = Path(__file__).parent.parent
WIKI_PAGE_DIRS = ["entities", "executives", "financials", "deals", "industry", "relationships", "queries", "_staging"]
EXCLUDE_DIRS = ["raw", "_archive", "_staging", ".obsidian", "prepared_docs", "scripts"]

# ── 1. Orphan Pages ─────────────────────────────────────────────

def find_orphan_pages(wiki_dir):
    """Pages sans aucun [[lien]] entrant depuis d'autres pages du wiki."""
    all_pages = set()
    inbound_links = defaultdict(set)

    for fpath in wiki_dir.rglob("*.md"):
        rel = fpath.relative_to(wiki_dir)
        if any(p in rel.parts for p in EXCLUDE_DIRS):
            continue
        # Skip SCHEMA.md and log.md for orphan counting, but DO scan index.md links
        if rel.name in ("SCHEMA.md", "log.md", "index.md"):
            continue
        all_pages.add(rel)

        content = fpath.read_text()
        for match in re.finditer(r'\[\[([^\]]+)\]\]', content):
            target = match.group(1).strip()
            target = target.split("|")[0].strip()
            inbound_links[target].add(rel)

    # Also collect links from index.md (it protects pages from orphan status)
    index_path = wiki_dir / "index.md"
    if index_path.exists():
        idx_content = index_path.read_text()
        for match in re.finditer(r'\[\[([^\]]+)\]\]', idx_content):
            target = match.group(1).strip()
            target = target.split("|")[0].strip()
            inbound_links[target].add(index_path)

    orphans = []
    for page in sorted(all_pages):
        page_name = page.stem
        # Check: is this page referenced by any other page OR index.md?
        linked_to = inbound_links.get(page_name, set()) | inbound_links.get(page.name, set()) | inbound_links.get(str(page), set())
        if not linked_to:
            orphans.append(str(page))

    return orphans


# ── 2. Broken Wikilinks ─────────────────────────────────────────

def find_broken_wikilinks(wiki_dir):
    """Liens [[page]] qui pointent vers des fichiers qui n'existent pas."""
    existing = set()
    for fpath in wiki_dir.rglob("*.md"):
        if any(p in fpath.relative_to(wiki_dir).parts for p in ["raw", "_staging", "prepared_docs", ".obsidian", "scripts"]):
            continue
        existing.add(fpath.stem)

    broken = []
    for fpath in wiki_dir.rglob("*.md"):
        rel = fpath.relative_to(wiki_dir)
        if any(p in rel.parts for p in EXCLUDE_DIRS + ["_staging"]):
            continue
        # Skip SCHEMA.md (uses [[wikilinks]] as examples, not real pages)
        # and log.md (may reference deleted pages)
        if rel.name in ("SCHEMA.md", "log.md"):
            continue
        content = fpath.read_text()
        for match in re.finditer(r'\[\[([^\]]+)\]\]', content):
            target = match.group(1).strip()
            target = target.split("|")[0].strip()
            if target not in existing:
                broken.append((str(rel), target))

    return broken


# ── 3. Index Completeness ───────────────────────────────────────

def check_index_completeness(wiki_dir):
    """Pages wiki absentes de index.md."""
    index_path = wiki_dir / "index.md"
    if not index_path.exists():
        return [], ["index.md manquant !"]

    index_content = index_path.read_text()
    indexed_pages = set()
    for match in re.finditer(r'\[\[([^\]]+)\]\]', index_content):
        indexed_pages.add(match.group(1).strip().lower())

    wiki_pages = set()
    for fpath in wiki_dir.rglob("*.md"):
        rel = fpath.relative_to(wiki_dir)
        if any(p in rel.parts for p in EXCLUDE_DIRS + ["_staging"]):
            continue
        if rel.name in ("SCHEMA.md", "index.md", "log.md"):
            continue
        wiki_pages.add(fpath.stem.lower())

    missing = sorted([p for p in wiki_pages if p not in indexed_pages])
    extra = sorted([p for p in indexed_pages if p not in wiki_pages])

    return missing, extra


# ── 4. Frontmatter Validation ──────────────────────────────────

REQUIRED_FIELDS = {"title", "created", "updated", "type", "tags", "sources"}

def validate_frontmatter(wiki_dir):
    """Vérifie que les pages wiki ont les champs frontmatter requis."""
    issues = []
    taxonomy_tags = extract_taxonomy(wiki_dir)

    for fpath in wiki_dir.rglob("*.md"):
        rel = fpath.relative_to(wiki_dir)
        if any(p in rel.parts for p in EXCLUDE_DIRS + ["_staging"]):
            continue
        if rel.name in ("SCHEMA.md", "index.md", "log.md"):
            continue

        content = fpath.read_text()
        if not content.startswith("---"):
            issues.append((str(rel), "Pas de frontmatter YAML"))
            continue

        parts = content.split("---", 2)
        if len(parts) < 3:
            issues.append((str(rel), "Frontmatter mal formé"))
            continue

        try:
            fm = yaml.safe_load(parts[1])
        except yaml.YAMLError:
            issues.append((str(rel), "Frontmatter YAML invalide"))
            continue

        if not isinstance(fm, dict):
            issues.append((str(rel), "Frontmatter vide"))
            continue

        for field in REQUIRED_FIELDS:
            if field not in fm or fm[field] is None:
                issues.append((str(rel), f"Champ requis manquant : {field}"))
            elif field == "tags":
                if not isinstance(fm["tags"], list):
                    issues.append((str(rel), "tags doit être une liste"))
                elif taxonomy_tags:
                    for tag in fm["tags"]:
                        if tag not in taxonomy_tags:
                            issues.append((str(rel), f"Tag hors taxonomie : '{tag}'"))

    return issues


def extract_taxonomy(wiki_dir):
    """Extrait la liste des tags autorisés depuis SCHEMA.md."""
    schema_path = wiki_dir / "SCHEMA.md"
    if not schema_path.exists():
        return set()

    content = schema_path.read_text()
    tags = set()
    # Cherche les listes de tags dans la taxonomie (lignes avec `)
    for line in content.split("\n"):
        if "tags:" in line.lower() or "entity_tag" in line:
            # Extraire les mots entre backticks
            for m in re.finditer(r'`([a-z\-]+)`', line):
                tags.add(m.group(1))
        # Lignes de tableau de taxonomie
        if "|" in line and "tag" in line.lower():
            for m in re.finditer(r'[` ]([a-z\-]+)[`,]', line):
                t = m.group(1).strip()
                if t and len(t) > 2:
                    tags.add(t)

    return tags


# ── 5. Stale Content ────────────────────────────────────────────

def find_stale_pages(wiki_dir, days=90):
    """Pages dont updated date > 90 jours."""
    stale = []
    cutoff = datetime.now() - timedelta(days=days)

    for fpath in wiki_dir.rglob("*.md"):
        rel = fpath.relative_to(wiki_dir)
        if any(p in rel.parts for p in EXCLUDE_DIRS + ["_staging"]):
            continue
        if rel.name in ("SCHEMA.md", "index.md", "log.md"):
            continue

        content = fpath.read_text()
        if not content.startswith("---"):
            continue

        parts = content.split("---", 2)
        if len(parts) < 3:
            continue

        try:
            fm = yaml.safe_load(parts[1])
        except yaml.YAMLError:
            continue

        if not isinstance(fm, dict):
            continue

        updated = fm.get("updated")
        if updated:
            try:
                page_date = datetime.strptime(str(updated), "%Y-%m-%d")
                if page_date < cutoff:
                    stale.append((str(rel), updated))
            except ValueError:
                stale.append((str(rel), f"Date invalide: {updated}"))

    return stale


# ── 6. Page Size ────────────────────────────────────────────────

def find_oversized_pages(wiki_dir, max_lines=300):
    """Pages dépassant le seuil de lignes."""
    oversized = []
    for fpath in wiki_dir.rglob("*.md"):
        rel = fpath.relative_to(wiki_dir)
        if any(p in rel.parts for p in EXCLUDE_DIRS + ["_staging", "raw", "prepared_docs"]):
            continue
        if rel.name in ("SCHEMA.md", "log.md"):
            continue

        with open(fpath) as f:
            lines = f.readlines()

        if len(lines) > max_lines:
            oversized.append((str(rel), len(lines)))

    return sorted(oversized, key=lambda x: -x[1])


# ── 7. Image Links ─────────────────────────────────────────────

def find_image_artifacts(wiki_dir):
    """Traces d'images PDF dans les pages wiki."""
    issues = []
    for fpath in wiki_dir.rglob("*.md"):
        rel = fpath.relative_to(wiki_dir)
        if any(p in rel.parts for p in EXCLUDE_DIRS + ["raw", "prepared_docs"]):
            continue

        content = fpath.read_text()
        # Cherche ![](_page_X_...) patterns
        for i, line in enumerate(content.split("\n"), 1):
            if re.search(r'!\[\]\(_page_\d+_', line):
                issues.append((str(rel), i, line.strip()[:80]))

    return issues


# ── 8. Log Size ────────────────────────────────────────────────

def check_log_size(wiki_dir, max_entries=500):
    """Vérifie si log.md approche la limite de rotation."""
    log_path = wiki_dir / "log.md"
    if not log_path.exists():
        return 0

    content = log_path.read_text()
    entries = len(re.findall(r'^## \[', content, re.MULTILINE))
    return entries


# ── Main ────────────────────────────────────────────────────────

def main():
    quick = "--quick" in sys.argv
    fix_mode = "--fix" in sys.argv

    report = []
    report.append("# Lint Report — CIB Client Knowledge Wiki")
    report.append(f"Date : {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append(f"Mode : {'quick' if quick else 'complet'}")
    report.append("")

    # ── 1. Orphans ──
    report.append("## 1. Pages Orphelines (aucun lien entrant)")
    orphans = find_orphan_pages(WIKI_DIR)
    if orphans:
        for p in orphans:
            report.append(f"  ⚠️  {p}")
        report.append(f"  → {len(orphans)} page(s) orpheline(s)")
    else:
        report.append("  ✅ Aucune page orpheline")
    report.append("")

    if quick:
        print("\n".join(report))
        return

    # ── 2. Broken wikilinks ──
    report.append("## 2. Liens Brisés ([[page]] inexistante)")
    broken = find_broken_wikilinks(WIKI_DIR)
    if broken:
        for page, target in broken[:30]:
            report.append(f"  ❌ {page} → [[{target}]]")
        if len(broken) > 30:
            report.append(f"  ... et {len(broken) - 30} autres")
    else:
        report.append("  ✅ Aucun lien brisé")
    report.append("")

    # ── 3. Index completeness ──
    report.append("## 3. Index vs Pages")
    missing, extra = check_index_completeness(WIKI_DIR)
    if missing:
        for p in missing:
            report.append(f"  ⚠️  Page absente de index.md : [[{p}]]")
    else:
        report.append("  ✅ Toutes les pages sont dans index.md")
    if extra:
        for p in extra:
            report.append(f"  ℹ️  Dans index.md mais page inexistante : [[{p}]]")
    report.append("")

    # ── 4. Frontmatter ──
    report.append("## 4. Frontmatter")
    fm_issues = validate_frontmatter(WIKI_DIR)
    if fm_issues:
        for page, issue in fm_issues:
            report.append(f"  ⚠️  {page} : {issue}")
    else:
        report.append("  ✅ Tous les frontmatters sont valides")
    report.append("")

    # ── 5. Stale ──
    report.append("## 5. Contenu Stale (> 90 jours)")
    stale = find_stale_pages(WIKI_DIR)
    if stale:
        for page, date in stale:
            report.append(f"  ⏳ {page} (dernière màj : {date})")
    else:
        report.append("  ✅ Rien de stale")
    report.append("")

    # ── 6. Oversized ──
    report.append("## 6. Pages Volumineuses (> 300 lignes)")
    oversized = find_oversized_pages(WIKI_DIR)
    if oversized:
        for page, lines in oversized:
            report.append(f"  📏 {page} ({lines} lignes)")
    else:
        report.append("  ✅ Rien de volumineux")
    report.append("")

    # ── 7. Image artifacts ──
    report.append("## 7. Traces d'Images PDF")
    images = find_image_artifacts(WIKI_DIR)
    if images:
        for page, line, text in images:
            report.append(f"  ❌ {page}:{line} → {text}")
    else:
        report.append("  ✅ Aucune trace d'image PDF")
    report.append("")

    # ── 8. Log size ──
    report.append("## 8. Taille du Log")
    log_entries = check_log_size(WIKI_DIR)
    report.append(f"  📝 {log_entries} entrées dans log.md")
    if log_entries > 450:
        report.append("  ⚠️  Approche la limite de rotation (500)")
    report.append("")

    # ── Summary ──
    total_issues = len(orphans) + len(broken) + len(missing) + len(fm_issues) + len(stale) + len(oversized) + len(images)
    report.append(f"---")
    report.append(f"**Total : {total_issues} issue(s) détectée(s)**")
    report.append(f"Orphelines: {len(orphans)} | Liens brisés: {len(broken)} | Index: {len(missing)} | Frontmatter: {len(fm_issues)} | Stale: {len(stale)} | Volumineuses: {len(oversized)} | Images: {len(images)} | Log: {log_entries}")

    print("\n".join(report))


if __name__ == "__main__":
    main()