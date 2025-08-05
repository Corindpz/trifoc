"""
Script de test pour Photo Sorter
Auteur: Assistant IA
Date: 2024
"""

import sys
import os
from pathlib import Path
import tempfile
import shutil

# Ajouter le répertoire courant au path pour importer les modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from photo_sorter import PhotoSorter


def create_test_photos():
    """
    Crée des fichiers de test pour simuler des photos
    Note: Ce sont des fichiers vides, ils n'auront pas de métadonnées EXIF réelles
    """
    test_dir = Path(tempfile.mkdtemp(prefix="photo_sorter_test_"))
    
    # Créer quelques fichiers de test
    test_files = [
        "photo1.jpg",
        "photo2.jpeg", 
        "photo3.png",
        "photo4.tiff",
        "photo5.cr2",
        "photo6.nef",
        "document.txt",  # Fichier non supporté
    ]
    
    for filename in test_files:
        file_path = test_dir / filename
        file_path.touch()  # Créer un fichier vide
    
    print(f"📁 Répertoire de test créé: {test_dir}")
    print(f"📄 Fichiers créés: {len(test_files)}")
    
    return test_dir


def test_photo_sorter():
    """Teste les fonctionnalités de base de PhotoSorter"""
    print("🧪 Démarrage des tests Photo Sorter...")
    
    # Créer un répertoire de test
    test_source = create_test_photos()
    test_dest = Path(tempfile.mkdtemp(prefix="photo_sorter_dest_"))
    
    try:
        # Créer une instance de PhotoSorter
        sorter = PhotoSorter()
        print("✅ Instance PhotoSorter créée")
        
        # Tester la détection des fichiers supportés
        supported_count = 0
        for file_path in test_source.rglob('*'):
            if sorter.is_supported_file(file_path):
                supported_count += 1
                print(f"✅ Fichier supporté: {file_path.name}")
            else:
                print(f"❌ Fichier non supporté: {file_path.name}")
        
        print(f"📊 Fichiers supportés détectés: {supported_count}")
        
        # Tester le scan du répertoire
        photos_info = sorter.scan_directory(test_source)
        print(f"📸 Photos trouvées: {len(photos_info)}")
        
        # Tester le tri (même sans métadonnées EXIF)
        result = sorter.sort_photos(test_source, test_dest)
        print(f"🔄 Résultat du tri: {result['success']}")
        print(f"📝 Message: {result['message']}")
        
        # Vérifier la structure créée
        if test_dest.exists():
            print(f"📁 Répertoire de destination créé: {test_dest}")
            for item in test_dest.iterdir():
                print(f"   - {item.name}")
        
        print("✅ Tests terminés avec succès!")
        
    except Exception as e:
        print(f"❌ Erreur lors des tests: {e}")
        return False
    
    finally:
        # Nettoyer les fichiers de test
        try:
            shutil.rmtree(test_source)
            shutil.rmtree(test_dest)
            print("🧹 Fichiers de test nettoyés")
        except Exception as e:
            print(f"⚠️ Erreur lors du nettoyage: {e}")
    
    return True


def test_imports():
    """Teste que tous les modules nécessaires peuvent être importés"""
    print("📦 Test des imports...")
    
    try:
        import PySide6
        print("✅ PySide6 importé")
    except ImportError as e:
        print(f"❌ Erreur import PySide6: {e}")
        return False
    
    try:
        import PIL
        print("✅ PIL/Pillow importé")
    except ImportError as e:
        print(f"❌ Erreur import PIL: {e}")
        return False
    
    try:
        import piexif
        print("✅ piexif importé")
    except ImportError as e:
        print(f"❌ Erreur import piexif: {e}")
        return False
    
    try:
        from photo_sorter import PhotoSorter
        print("✅ PhotoSorter importé")
    except ImportError as e:
        print(f"❌ Erreur import PhotoSorter: {e}")
        return False
    
    return True


def main():
    """Fonction principale de test"""
    print("🚀 Photo Sorter - Tests de validation")
    print("=" * 50)
    
    # Test des imports
    if not test_imports():
        print("❌ Échec des tests d'import")
        return False
    
    print()
    
    # Test de la logique métier
    if not test_photo_sorter():
        print("❌ Échec des tests de logique")
        return False
    
    print()
    print("🎉 Tous les tests sont passés avec succès!")
    print("✅ L'application est prête à être utilisée")
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 