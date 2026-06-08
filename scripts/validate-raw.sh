#!/usr/bin/env bash
# validate-raw.sh
# Détecte et corrige les artefacts de numérotation de ligne dans raw/
#
# Problème : quand un fichier raw a été créé via execute_code() en utilisant
# read_file() (qui retourne les lignes avec le format "N|contenu"), le corps
# du fichier se retrouve pollué par des préfixes "     N|" sur chaque ligne.
#
# Utilisation : ./scripts/validate-raw.sh          # check + affiche les problèmes
#               ./scripts/validate-raw.sh --fix     # check + corrige automatiquement

set -euo pipefail

WIKI_DIR="$(cd "$(dirname "$0")/.." && pwd)"
RAW_DIR="$WIKI_DIR/raw"
EXIT_CODE=0
FIX_MODE=false

if [[ "${1:-}" == "--fix" ]]; then
    FIX_MODE=true
fi

echo "🔍 Validation des fichiers sources dans $RAW_DIR"
echo ""

# Parcourir tous les fichiers .md dans raw/
found_corrupted=0
fixed_corrupted=0

while IFS= read -r file; do
    # Vérifier si le fichier contient des lignes avec le motif N| en début de ligne
    # (avec ou sans padding d'espaces)
    if grep -qP '^\s*\d+\|' "$file"; then
        echo "❌ CORROMPU: $file"
        lines=$(grep -cP '^\s*\d+\|' "$file")
        echo "   → $lines lignes avec artefacts de numérotation"
        found_corrupted=$((found_corrupted + 1))

        if $FIX_MODE; then
            # Corriger : retirer le motif N| en début de ligne
            # Utilise sed avec l'option -i pour modification inline
            # Le motif: début de ligne ^ suivi de 0+ espaces, 1+ chiffres, pipe
            sed -i 's/^\s*[0-9][0-9]*|//' "$file"
            echo "   ✅ Corrigé"
            fixed_corrupted=$((fixed_corrupted + 1))
        fi
    fi
done < <(find "$RAW_DIR" -name '*.md' -type f)

echo ""
if [ "$found_corrupted" -eq 0 ]; then
    echo "✅ Aucun fichier corrompu trouvé."
else
    echo "⚠️  $found_corrupted fichier(s) corrompu(s) trouvé(s)."
    if $FIX_MODE; then
        echo "✅ $fixed_corrupted fichier(s) corrigé(s)."
    else
        echo "   → Relance avec --fix pour corriger automatiquement."
        EXIT_CODE=1
    fi
fi

exit $EXIT_CODE
