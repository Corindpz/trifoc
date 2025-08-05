# 🔧 Instructions de Build - Photo Sorter

Guide complet pour créer des exécutables de Photo Sorter sur Windows et macOS.

## 📋 Prérequis

### Windows
- Python 3.8+ installé
- pip installé
- Accès Internet pour télécharger les dépendances

### macOS
- Python 3.8+ installé (recommandé via Homebrew)
- pip installé
- Xcode Command Line Tools (pour certaines dépendances)

## 🚀 Création de l'exécutable

### Méthode automatique (recommandée)

1. **Ouvrir un terminal/command prompt**
2. **Naviguer vers le dossier du projet**
   ```bash
   cd "chemin/vers/photo-sorter"
   ```
3. **Lancer le script de build**
   ```bash
   python build_exe.py
   ```

Le script va automatiquement :
- ✅ Installer PyInstaller si nécessaire
- ✅ Créer le fichier de configuration
- ✅ Construire l'exécutable
- ✅ Créer les scripts de lancement

### Méthode manuelle

Si vous préférez utiliser PyInstaller directement :

#### Windows
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name=PhotoSorter --add-data="config.py;." --add-data="photo_sorter.py;." main.py
```

#### macOS
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name=PhotoSorter --add-data="config.py:." --add-data="photo_sorter.py:." main.py
```

## 📁 Résultat

Après la construction, vous trouverez :

```
dist/
└── PhotoSorter.exe (Windows)
    PhotoSorter (macOS/Linux)

launch_photosorter.bat (Windows)
launch_photosorter.sh (macOS/Linux)
```

## 🎮 Utilisation de l'exécutable

### Windows
- **Double-clic** sur `PhotoSorter.exe`
- Ou double-clic sur `launch_photosorter.bat`

### macOS
- **Double-clic** sur `PhotoSorter`
- Ou exécuter `./launch_photosorter.sh` dans le terminal

### Linux
- Exécuter `./PhotoSorter` dans le terminal
- Ou `./launch_photosorter.sh`

## 🍎 Spécificités macOS

### Autorisation d'exécution
Sur macOS, vous devrez peut-être autoriser l'exécution :

1. **Première exécution** : Clic droit sur l'exécutable → "Ouvrir"
2. **Préférences Système** → "Sécurité et confidentialité" → "Autoriser"

### Installation dans Applications
```bash
# Copier l'exécutable dans Applications
cp dist/PhotoSorter /Applications/
```

### Création d'un .app bundle (optionnel)
```bash
# Installer py2app
pip install py2app

# Créer le bundle
python setup.py py2app
```

## 🐛 Dépannage

### Erreur "Module not found"
```bash
pip install -r requirements.txt
```

### Erreur PyInstaller
```bash
pip uninstall pyinstaller
pip install pyinstaller==5.13.0
```

### Exécutable qui ne démarre pas
1. **Vérifier les dépendances** : `pip list`
2. **Tester en mode console** : Retirer `--windowed`
3. **Vérifier les logs** : Exécuter depuis le terminal

### Problèmes macOS
```bash
# Vérifier les permissions
chmod +x PhotoSorter

# Vérifier l'architecture
file PhotoSorter
```

## 📦 Distribution

### Windows
- Copier `PhotoSorter.exe` n'importe où
- Créer un raccourci sur le bureau
- Optionnel : Créer un installateur avec Inno Setup

### macOS
- Copier `PhotoSorter` dans `/Applications/`
- Ou créer un .dmg avec Disk Utility

### Linux
- Copier `PhotoSorter` dans `/usr/local/bin/`
- Ou créer un package .deb/.rpm

## 🔧 Personnalisation

### Ajouter une icône
```bash
# Windows (.ico)
pyinstaller --onefile --windowed --icon=icon.ico main.py

# macOS (.icns)
pyinstaller --onefile --windowed --icon=icon.icns main.py
```

### Optimiser la taille
```bash
# Exclure les modules inutiles
pyinstaller --onefile --windowed --exclude-module=matplotlib main.py
```

### Mode debug
```bash
# Garder la console pour voir les erreurs
pyinstaller --onefile main.py  # Sans --windowed
```

## 📊 Comparaison des tailles

| Plateforme | Taille approximative |
|------------|---------------------|
| Windows    | 50-80 MB           |
| macOS      | 60-90 MB           |
| Linux      | 45-75 MB           |

## 🎯 Bonnes pratiques

1. **Tester sur une machine propre** avant distribution
2. **Vérifier toutes les fonctionnalités** dans l'exécutable
3. **Inclure un README** avec l'exécutable
4. **Signer l'exécutable** (macOS/Windows) pour éviter les avertissements
5. **Créer des versions** pour différentes architectures (x86_64, arm64)

## 🔄 Mise à jour

Pour mettre à jour l'exécutable :

1. **Modifier le code source**
2. **Relancer le build** : `python build_exe.py`
3. **Remplacer l'ancien exécutable**

## 📞 Support

En cas de problème :
1. Vérifier les logs de build
2. Tester en mode console
3. Vérifier la compatibilité Python/PyInstaller
4. Consulter la documentation PyInstaller

---

**🎉 Votre exécutable Photo Sorter est prêt !** 