"""
Photo Sorter - Application de tri automatique de photos par focale
Auteur: Assistant IA
Date: 2024
"""

import os
import shutil
import logging
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import piexif
from PIL import Image, ExifTags

# Configuration du logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


@dataclass
class PhotoInfo:
    """Classe pour stocker les informations d'une photo"""
    file_path: Path
    focal_length: Optional[float]
    filename: str


class PhotoSorter:
    """
    Classe principale pour le tri des photos selon leur focale
    """
    
    def __init__(self):
        self.supported_extensions = {'.jpg', '.jpeg', '.png', '.tiff', '.tif', '.raw', '.cr2', '.nef', '.arw'}
        self.photos_info: List[PhotoInfo] = []
        self.focal_groups: Dict[str, List[PhotoInfo]] = {}
    
    def is_supported_file(self, file_path: Path) -> bool:
        """
        Vérifie si le fichier est supporté (extension et existence)
        
        Args:
            file_path: Chemin vers le fichier
            
        Returns:
            bool: True si le fichier est supporté
        """
        return (file_path.suffix.lower() in self.supported_extensions and 
                file_path.is_file())
    
    def extract_focal_length(self, file_path: Path) -> Optional[float]:
        """
        Extrait la focale depuis les métadonnées EXIF
        
        Args:
            file_path: Chemin vers le fichier photo
            
        Returns:
            Optional[float]: Focale en mm ou None si non trouvée
        """
        try:
            # Essayer d'abord avec piexif (plus fiable pour les RAW)
            exif_dict = piexif.load(str(file_path))
            if 'Exif' in exif_dict:
                focal_length = exif_dict['Exif'].get(piexif.ExifIFD.FocalLength)
                if focal_length:
                    # piexif retourne un tuple (numérateur, dénominateur)
                    if isinstance(focal_length, tuple) and len(focal_length) == 2:
                        return focal_length[0] / focal_length[1]
                    return float(focal_length)
            
            # Fallback avec PIL
            with Image.open(file_path) as img:
                exif = img.getexif()
                if exif:
                    # Chercher la clé de focale
                    for tag_id in exif:
                        tag = ExifTags.TAGS.get(tag_id, tag_id)
                        if tag == 'FocalLength':
                            focal_length = exif.get(tag_id)
                            if focal_length:
                                if isinstance(focal_length, tuple):
                                    return focal_length[0] / focal_length[1]
                                return float(focal_length)
            
            return None
            
        except Exception as e:
            logger.warning(f"Erreur lors de l'extraction EXIF de {file_path}: {e}")
            return None
    
    def scan_directory(self, source_dir: Path) -> List[PhotoInfo]:
        """
        Scanne un répertoire et extrait les informations des photos
        
        Args:
            source_dir: Répertoire source à scanner
            
        Returns:
            List[PhotoInfo]: Liste des informations des photos trouvées
        """
        photos_info = []
        
        if not source_dir.exists():
            raise ValueError(f"Le répertoire {source_dir} n'existe pas")
        
        logger.info(f"Scan du répertoire: {source_dir}")
        
        # Scanner récursivement tous les fichiers
        for file_path in source_dir.rglob('*'):
            if self.is_supported_file(file_path):
                focal_length = self.extract_focal_length(file_path)
                photo_info = PhotoInfo(
                    file_path=file_path,
                    focal_length=focal_length,
                    filename=file_path.name
                )
                photos_info.append(photo_info)
                
                if focal_length:
                    logger.info(f"Photo trouvée: {file_path.name} - Focale: {focal_length}mm")
                else:
                    logger.warning(f"Photo sans focale détectée: {file_path.name}")
        
        logger.info(f"Total photos trouvées: {len(photos_info)}")
        return photos_info
    
    def group_by_focal_length(self, photos_info: List[PhotoInfo]) -> Dict[str, List[PhotoInfo]]:
        """
        Groupe les photos par focale
        
        Args:
            photos_info: Liste des informations des photos
            
        Returns:
            Dict[str, List[PhotoInfo]]: Photos groupées par focale
        """
        focal_groups = {}
        
        for photo in photos_info:
            if photo.focal_length is not None:
                # Arrondir la focale à l'entier le plus proche pour le nommage
                focal_key = f"{int(round(photo.focal_length))}mm"
                if focal_key not in focal_groups:
                    focal_groups[focal_key] = []
                focal_groups[focal_key].append(photo)
        
        # Trier les groupes par focale
        return dict(sorted(focal_groups.items(), key=lambda x: int(x[0].replace('mm', ''))))
    
    def copy_photos_to_destination(self, focal_groups: Dict[str, List[PhotoInfo]], 
                                 destination_dir: Path) -> Tuple[int, int]:
        """
        Copie les photos dans les dossiers de destination organisés par focale
        
        Args:
            focal_groups: Photos groupées par focale
            destination_dir: Répertoire de destination
            
        Returns:
            Tuple[int, int]: (nombre de photos copiées, nombre de photos ignorées)
        """
        if not destination_dir.exists():
            destination_dir.mkdir(parents=True, exist_ok=True)
        
        copied_count = 0
        ignored_count = 0
        
        for focal_length, photos in focal_groups.items():
            # Créer le sous-dossier pour cette focale
            focal_dir = destination_dir / focal_length
            focal_dir.mkdir(exist_ok=True)
            
            logger.info(f"Copie des photos {focal_length} dans {focal_dir}")
            
            for photo in photos:
                try:
                    # Copier le fichier
                    dest_path = focal_dir / photo.filename
                    
                    # Gérer les doublons de noms
                    counter = 1
                    original_dest_path = dest_path
                    while dest_path.exists():
                        stem = original_dest_path.stem
                        suffix = original_dest_path.suffix
                        dest_path = focal_dir / f"{stem}_{counter}{suffix}"
                        counter += 1
                    
                    shutil.copy2(photo.file_path, dest_path)
                    copied_count += 1
                    logger.debug(f"Copié: {photo.filename} -> {dest_path}")
                    
                except Exception as e:
                    logger.error(f"Erreur lors de la copie de {photo.filename}: {e}")
                    ignored_count += 1
        
        return copied_count, ignored_count
    
    def sort_photos(self, source_dir: Path, destination_dir: Path) -> Dict[str, any]:
        """
        Méthode principale pour trier les photos
        
        Args:
            source_dir: Répertoire source
            destination_dir: Répertoire de destination
            
        Returns:
            Dict: Résultats du tri
        """
        try:
            logger.info("Début du tri des photos")
            
            # Scanner le répertoire source
            photos_info = self.scan_directory(source_dir)
            
            if not photos_info:
                return {
                    'success': False,
                    'message': 'Aucune photo trouvée dans le répertoire source',
                    'total_photos': 0,
                    'copied_photos': 0,
                    'ignored_photos': 0,
                    'focal_groups': {}
                }
            
            # Grouper par focale
            focal_groups = self.group_by_focal_length(photos_info)
            
            if not focal_groups:
                return {
                    'success': False,
                    'message': 'Aucune photo avec focale détectée',
                    'total_photos': len(photos_info),
                    'copied_photos': 0,
                    'ignored_photos': len(photos_info),
                    'focal_groups': {}
                }
            
            # Copier les photos
            copied_count, ignored_count = self.copy_photos_to_destination(focal_groups, destination_dir)
            
            result = {
                'success': True,
                'message': f'Tri terminé avec succès. {copied_count} photos copiées.',
                'total_photos': len(photos_info),
                'copied_photos': copied_count,
                'ignored_photos': ignored_count,
                'focal_groups': {k: len(v) for k, v in focal_groups.items()}
            }
            
            logger.info(f"Tri terminé: {result}")
            return result
            
        except Exception as e:
            logger.error(f"Erreur lors du tri: {e}")
            return {
                'success': False,
                'message': f'Erreur lors du tri: {str(e)}',
                'total_photos': 0,
                'copied_photos': 0,
                'ignored_photos': 0,
                'focal_groups': {}
            } 