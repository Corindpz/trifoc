# 📸 Photo Sorter - Tri automatique de photos par focale

Une application de bureau Python moderne et élégante pour trier automatiquement vos photos selon leur focale en utilisant les métadonnées EXIF.

## ✨ Fonctionnalités

- **🎯 Tri automatique** : Trie les photos selon leur focale détectée dans les métadonnées EXIF
- **📁 Support multi-format** : JPEG, PNG, TIFF, RAW (CR2, NEF, ARW, DNG, RAF, ORF, PEF, SRW)
- **🎨 Interface moderne** : Design noir et blanc sobre avec dégradés et effets visuels
- **📂 Tri intelligent** : Crée automatiquement des dossiers par focale (ex: `85mm`, `35mm`)
- **🛡️ Gestion des erreurs** : Ignore les fichiers sans métadonnées EXIF
- **⚡ Interface responsive** : Ne gèle pas pendant le traitement grâce aux threads
- **🎭 Thème sombre élégant** : Interface moderne avec animations et effets de survol
- **📊 Logs détaillés** : Suivi en temps réel avec emojis et statistiques

## 🎨 Design moderne

L'application propose une interface utilisateur moderne avec :
- **Dégradés subtils** : Arrière-plans et boutons avec dégradés élégants
- **Effets de survol** : Animations et transitions fluides
- **Typographie soignée** : Polices modernes avec espacement optimisé
- **Icônes emoji** : Interface intuitive avec emojis descriptifs
- **Bordures arrondies** : Design moderne avec coins arrondis
- **Ombres et profondeur** : Effets visuels pour une meilleure hiérarchie

## 📋 Prérequis

- Python 3.8 ou supérieur
- Windows 10/11 ou macOS 10.14+

## 🚀 Installation

1. **Cloner ou télécharger le projet**
   ```bash
   git clone <url-du-repo>
   cd photo-sorter
   ```

2. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Utilisation

1. **Lancer l'application**
   ```bash
   python main.py
   ```

2. **Sélectionner le dossier source**
   - Cliquez sur "🔍 Parcourir..." à côté de "📁 Répertoire source"
   - Sélectionnez le dossier contenant vos photos

3. **Choisir le dossier de destination**
   - Cliquez sur "🔍 Parcourir..." à côté de "📂 Répertoire de destination"
   - Sélectionnez où vous voulez créer les dossiers triés

4. **Lancer le tri**
   - Cliquez sur "🚀 Lancer le tri"
   - Confirmez l'opération
   - Suivez la progression dans la zone de logs avec emojis

## 📁 Structure de sortie

L'application crée automatiquement une structure de dossiers comme ceci :

```
Dossier de destination/
├── 📂 24mm/
│   ├── photo1.jpg
│   └── photo2.jpg
├── 📂 35mm/
│   ├── photo3.jpg
│   └── photo4.jpg
├── 📂 50mm/
│   └── photo5.jpg
└── 📂 85mm/
    ├── photo6.jpg
    └── photo7.jpg
```

## 🔧 Formats supportés

### 📸 Formats d'image
- JPEG (.jpg, .jpeg)
- PNG (.png)
- TIFF (.tiff, .tif)

### 🎞️ Formats RAW
- Canon (.cr2, .cr3)
- Nikon (.nef)
- Sony (.arw)
- Adobe (.dng)
- Fujifilm (.raf)
- Olympus (.orf)
- Pentax (.pef)
- Samsung (.srw)
- Et autres formats RAW courants

## 🛠️ Architecture technique

### 📂 Structure du code
```
photo-sorter/
├── main.py              # Interface graphique (PySide6)
├── photo_sorter.py      # Logique métier
├── config.py            # Configuration centralisée
├── requirements.txt     # Dépendances Python
├── test_app.py          # Tests de validation
└── README.md           # Documentation
```

### 🛠️ Technologies utilisées
- **PySide6** : Interface graphique moderne avec Qt6
- **Pillow** : Traitement d'images et métadonnées
- **piexif** : Lecture des métadonnées EXIF (plus fiable pour les RAW)
- **pathlib** : Gestion des chemins de fichiers
- **threading** : Traitement asynchrone

### 🏗️ Classes principales
- `PhotoSorter` : Logique de tri et extraction EXIF
- `PhotoSorterGUI` : Interface utilisateur moderne
- `SortingWorker` : Thread de traitement asynchrone
- `PhotoInfo` : Structure de données pour les photos

## 🎨 Interface utilisateur

L'interface suit un design minimaliste noir et blanc moderne :
- **🎭 Fond dégradé** : Dégradé subtil du noir au gris foncé
- **✨ Contraste élevé** : Lisibilité optimale avec blanc sur fond sombre
- **🎯 Boutons stylisés** : Effets de survol, pression et dégradés
- **📝 Zone de logs** : Suivi en temps réel avec emojis et formatage
- **📊 Barre de progression** : Indication visuelle du traitement
- **🔍 Icônes intuitives** : Interface claire avec emojis descriptifs

## 🔍 Détection de la focale

L'application utilise une approche en deux étapes pour extraire la focale :

1. **piexif** : Méthode principale, excellente pour les fichiers RAW
2. **Pillow** : Méthode de secours pour les formats JPEG/PNG

La focale est arrondie à l'entier le plus proche pour créer des groupes cohérents.

## ⚙️ Configuration

L'application est entièrement configurable via le fichier `config.py` :
- **Interface** : Couleurs, tailles, thèmes
- **Tri** : Formats supportés, gestion des doublons
- **Logs** : Niveau, format, auto-scroll
- **EXIF** : Bibliothèques, tags prioritaires
- **Messages** : Textes et emojis personnalisables

## ⚠️ Limitations

- Les photos sans métadonnées EXIF sont ignorées
- Les photos sans information de focale sont ignorées
- L'application copie les fichiers (ne les déplace pas)
- Les doublons de noms sont gérés automatiquement

## 🐛 Dépannage

### ❌ Erreur "Module not found"
```bash
pip install -r requirements.txt
```

### 📸 Photos non détectées
- Vérifiez que les photos ont des métadonnées EXIF
- Assurez-vous que le format est supporté
- Vérifiez les permissions d'accès aux fichiers

### 🖥️ Interface qui gèle
- L'application utilise des threads, elle ne devrait pas geler
- Si cela arrive, redémarrez l'application

## 📝 Logs et débogage

L'application génère des logs détaillés avec emojis :
- 🚀 Scan des répertoires
- 🔍 Détection des focales
- 📁 Copie des fichiers
- 📊 Statistiques finales

Les logs sont affichés dans l'interface et peuvent être utilisés pour diagnostiquer les problèmes.

## 🔄 Développement

### ➕ Ajouter un nouveau format
1. Ajouter l'extension dans `SORTING_CONFIG['supported_extensions']` dans `config.py`
2. Tester avec des fichiers du nouveau format

### 🎨 Modifier l'interface
- Les styles sont définis dans `setup_dark_theme()` et `config.py`
- Utilisez les classes CSS de PySide6 pour la personnalisation

### 🔧 Améliorer la détection EXIF
- Modifiez `extract_focal_length()` dans `PhotoSorter`
- Ajoutez de nouveaux tags EXIF si nécessaire

### ⚙️ Personnaliser la configuration
- Modifiez les paramètres dans `config.py`
- Ajoutez de nouveaux messages ou icônes

## 📄 Licence

Ce projet est fourni à des fins éducatives et personnelles.

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- 🐛 Signaler des bugs
- 💡 Proposer des améliorations
- ➕ Ajouter de nouveaux formats supportés
- 📚 Améliorer la documentation
- 🎨 Améliorer le design

---

**📸 Photo Sorter** - Tri automatique de photos par focale avec style moderne 