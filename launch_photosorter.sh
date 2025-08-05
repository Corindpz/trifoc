#!/bin/bash
# Lanceur Photo Sorter
# Compatible Windows, macOS et Linux

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EXECUTABLE="$SCRIPT_DIR/PhotoSorter"

if [ -f "$EXECUTABLE" ]; then
    echo "🚀 Lancement de Photo Sorter..."
    "$EXECUTABLE"
else
    echo "❌ Exécutable Photo Sorter non trouvé dans: $SCRIPT_DIR"
    echo "💡 Assurez-vous que le fichier PhotoSorter existe dans ce dossier"
    read -p "Appuyez sur Entrée pour fermer..."
fi
