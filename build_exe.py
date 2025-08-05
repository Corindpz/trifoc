#!/usr/bin/env python3
"""
Script de build pour créer l'exécutable Photo Sorter
Compatible Windows et macOS
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def install_pyinstaller():
    """Installe PyInstaller si nécessaire"""
    try:
        import PyInstaller
        print("✅ PyInstaller déjà installé")
    except ImportError:
        print("📦 Installation de PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✅ PyInstaller installé avec succès")

def create_spec_file():
    """Crée le fichier de spécification PyInstaller"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('config.py', '.'),
        ('photo_sorter.py', '.'),
    ],
    hiddenimports=[
        'PySide6.QtCore',
        'PySide6.QtGui', 
        'PySide6.QtWidgets',
        'PIL',
        'PIL._imagingtk',
        'PIL._tkinter_finder',
        'piexif',
        'pathlib',
        'threading',
        'typing',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='PhotoSorter',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)
'''
    
    with open('PhotoSorter.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    print("✅ Fichier PhotoSorter.spec créé")

def build_executable():
    """Construit l'exécutable"""
    system = platform.system()
    
    print(f"🚀 Construction de l'exécutable pour {system}...")
    
    if system == "Windows":
        # Build pour Windows
        cmd = [
            "pyinstaller",
            "--onefile",
            "--windowed",
            "--name=PhotoSorter",
            "--add-data=config.py;.",
            "--add-data=photo_sorter.py;.",
            "--hidden-import=PySide6.QtCore",
            "--hidden-import=PySide6.QtGui",
            "--hidden-import=PySide6.QtWidgets",
            "--hidden-import=PIL",
            "--hidden-import=PIL._imagingtk",
            "--hidden-import=PIL._tkinter_finder",
            "--hidden-import=piexif",
            "--hidden-import=pathlib",
            "--hidden-import=threading",
            "--hidden-import=typing",
            "main.py"
        ]
    elif system == "Darwin":  # macOS
        # Build pour macOS
        cmd = [
            "pyinstaller",
            "--onefile",
            "--windowed",
            "--name=PhotoSorter",
            "--add-data=config.py:.",
            "--add-data=photo_sorter.py:.",
            "--hidden-import=PySide6.QtCore",
            "--hidden-import=PySide6.QtGui",
            "--hidden-import=PySide6.QtWidgets",
            "--hidden-import=PIL",
            "--hidden-import=PIL._imagingtk",
            "--hidden-import=PIL._tkinter_finder",
            "--hidden-import=piexif",
            "--hidden-import=pathlib",
            "--hidden-import=threading",
            "--hidden-import=typing",
            "main.py"
        ]
    else:
        # Build pour Linux
        cmd = [
            "pyinstaller",
            "--onefile",
            "--windowed",
            "--name=PhotoSorter",
            "--add-data=config.py:.",
            "--add-data=photo_sorter.py:.",
            "--hidden-import=PySide6.QtCore",
            "--hidden-import=PySide6.QtGui",
            "--hidden-import=PySide6.QtWidgets",
            "--hidden-import=PIL",
            "--hidden-import=PIL._imagingtk",
            "--hidden-import=PIL._tkinter_finder",
            "--hidden-import=piexif",
            "--hidden-import=pathlib",
            "--hidden-import=threading",
            "--hidden-import=typing",
            "main.py"
        ]
    
    try:
        subprocess.check_call(cmd)
        print("✅ Exécutable construit avec succès!")
        
        # Vérifier où se trouve l'exécutable
        dist_dir = Path("dist")
        if dist_dir.exists():
            exe_files = list(dist_dir.glob("PhotoSorter*"))
            if exe_files:
                print(f"📁 Exécutable créé: {exe_files[0]}")
                return exe_files[0]
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Erreur lors de la construction: {e}")
        return None

def create_launcher_script():
    """Crée un script de lancement simple"""
    launcher_content = '''#!/bin/bash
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
'''
    
    with open('launch_photosorter.sh', 'w', encoding='utf-8') as f:
        f.write(launcher_content)
    
    # Rendre le script exécutable sur Unix
    if platform.system() != "Windows":
        os.chmod('launch_photosorter.sh', 0o755)
    
    print("✅ Script de lancement créé: launch_photosorter.sh")

def create_windows_batch():
    """Crée un fichier batch pour Windows"""
    batch_content = '''@echo off
REM Lanceur Photo Sorter pour Windows
echo 🚀 Lancement de Photo Sorter...

if exist "PhotoSorter.exe" (
    PhotoSorter.exe
) else (
    echo ❌ Exécutable PhotoSorter.exe non trouvé
    echo 💡 Assurez-vous que le fichier PhotoSorter.exe existe dans ce dossier
    pause
)
'''
    
    with open('launch_photosorter.bat', 'w', encoding='utf-8') as f:
        f.write(batch_content)
    
    print("✅ Fichier batch créé: launch_photosorter.bat")

def main():
    """Fonction principale"""
    print("🔧 Construction de Photo Sorter")
    print("=" * 50)
    
    # Vérifier que tous les fichiers nécessaires existent
    required_files = ['main.py', 'photo_sorter.py', 'config.py']
    for file in required_files:
        if not Path(file).exists():
            print(f"❌ Fichier manquant: {file}")
            return
    
    # Installer PyInstaller
    install_pyinstaller()
    
    # Créer le fichier spec
    create_spec_file()
    
    # Construire l'exécutable
    exe_path = build_executable()
    
    if exe_path:
        print("\n🎉 Construction terminée avec succès!")
        print(f"📁 Exécutable: {exe_path}")
        
        # Créer les scripts de lancement
        create_launcher_script()
        create_windows_batch()
        
        print("\n📋 Instructions d'utilisation:")
        print("1. L'exécutable se trouve dans le dossier 'dist'")
        print("2. Vous pouvez le copier n'importe où et le lancer")
        print("3. Sur Windows: double-cliquez sur PhotoSorter.exe")
        print("4. Sur macOS: double-cliquez sur PhotoSorter")
        print("5. Sur Linux: ./PhotoSorter")
        
        if platform.system() == "Darwin":
            print("\n🍎 Pour macOS:")
            print("- L'exécutable peut être mis dans le dossier Applications")
            print("- Vous devrez peut-être autoriser l'exécution dans Préférences Système > Sécurité")
        
    else:
        print("❌ Échec de la construction")

if __name__ == "__main__":
    main() 