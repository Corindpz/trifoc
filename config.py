"""
Configuration de l'application Photo Sorter
Auteur: Assistant IA
Date: 2024
"""

# Configuration de l'interface
UI_CONFIG = {
    'window_title': 'Photo Sorter - Tri par focale',
    'window_min_width': 700,
    'window_min_height': 600,
    'theme': 'dark',
    'accent_color': '#707070',
    'primary_color': '#4A4A4A',
    'background_gradient': {
        'start': '#0F0F0F',
        'end': '#1A1A1A'
    }
}

# Configuration du tri
SORTING_CONFIG = {
    'supported_extensions': {
        '.jpg', '.jpeg', '.png', '.tiff', '.tif',
        '.raw', '.cr2', '.cr3', '.nef', '.arw',
        '.dng', '.raf', '.orf', '.pef', '.srw'
    },
    'focal_rounding': True,  # Arrondir la focale à l'entier le plus proche
    'create_backup': False,  # Créer une sauvegarde avant le tri
    'preserve_original_structure': False,  # Préserver la structure originale
    'handle_duplicates': True,  # Gérer les doublons de noms
    'max_threads': 4  # Nombre maximum de threads pour le traitement
}

# Configuration des logs
LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(levelname)s - %(message)s',
    'max_log_lines': 1000,
    'auto_scroll': True,
    'show_timestamps': True
}

# Configuration des métadonnées EXIF
EXIF_CONFIG = {
    'primary_library': 'piexif',  # 'piexif' ou 'pillow'
    'fallback_library': 'pillow',
    'focal_length_tag': 'FocalLength',
    'camera_make_tag': 'Make',
    'camera_model_tag': 'Model',
    'date_time_tag': 'DateTime',
    'iso_tag': 'ISOSpeedRatings'
}

# Configuration des messages
MESSAGES = {
    'app_start': '🎉 Application Photo Sorter démarrée',
    'select_directories': '📋 Sélectionnez un répertoire source et un répertoire de destination',
    'tip_exif': '💡 Conseil: Utilisez des photos avec métadonnées EXIF pour un tri optimal',
    'sorting_start': '🚀 Démarrage du tri des photos...',
    'sorting_success': '✅ Tri terminé avec succès',
    'sorting_error': '❌ Erreur lors du tri',
    'no_photos_found': '📸 Aucune photo trouvée dans le répertoire source',
    'no_focal_detected': '🔍 Aucune focale détectée dans les photos',
    'photos_copied': '📁 Photos copiées avec succès',
    'photos_ignored': '⚠️ Photos ignorées (sans métadonnées)'
}

# Configuration des styles CSS
STYLES = {
    'title_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #FFFFFF, stop:1 #E0E0E0)',
    'button_gradient': 'qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #4A4A4A, stop:1 #3A3A3A)',
    'input_gradient': 'qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #2A2A2A, stop:1 #1E1E1E)',
    'progress_gradient': 'qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #707070, stop:1 #606060)',
    'border_radius': '10px',
    'border_width': '2px',
    'shadow_color': 'rgba(0,0,0,0.3)'
}

# Configuration des icônes
ICONS = {
    'app': '📸',
    'folder': '📁',
    'folder_open': '📂',
    'search': '🔍',
    'rocket': '🚀',
    'success': '✅',
    'error': '❌',
    'warning': '⚠️',
    'info': 'ℹ️',
    'photo': '📸',
    'stats': '📊',
    'folder_group': '📂',
    'start': '🎉',
    'tip': '💡'
} 