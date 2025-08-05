@echo off
REM Lanceur Photo Sorter pour Windows
echo 🚀 Lancement de Photo Sorter...

if exist "PhotoSorter.exe" (
    PhotoSorter.exe
) else (
    echo ❌ Exécutable PhotoSorter.exe non trouvé
    echo 💡 Assurez-vous que le fichier PhotoSorter.exe existe dans ce dossier
    pause
)
