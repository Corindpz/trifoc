"""
Photo Sorter - Interface graphique principale
Auteur: Assistant IA
Date: 2024
"""

import sys
import os
from pathlib import Path
from typing import Optional
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLineEdit, QLabel, QProgressBar, QTextEdit,
    QFileDialog, QMessageBox, QFrame, QSpacerItem, QSizePolicy
)
from PySide6.QtCore import Qt, QThread, Signal, QTimer
from PySide6.QtGui import QFont, QPalette, QColor, QIcon

from photo_sorter import PhotoSorter


class SortingWorker(QThread):
    """
    Thread de travail pour le tri des photos (évite le gel de l'interface)
    """
    progress_updated = Signal(str)
    finished = Signal(dict)
    error = Signal(str)
    
    def __init__(self, source_dir: Path, destination_dir: Path):
        super().__init__()
        self.source_dir = source_dir
        self.destination_dir = destination_dir
        self.sorter = PhotoSorter()
    
    def run(self):
        """Exécute le tri des photos"""
        try:
            self.progress_updated.emit("Début du scan du répertoire source...")
            result = self.sorter.sort_photos(self.source_dir, self.destination_dir)
            self.finished.emit(result)
        except Exception as e:
            self.error.emit(str(e))


class PhotoSorterGUI(QMainWindow):
    """
    Interface graphique principale de l'application
    """
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Photo Sorter - Tri par focale")
        self.setMinimumSize(600, 500)
        
        # Variables d'instance - initialiser avant de les utiliser
        self.source_edit = None
        self.dest_edit = None
        self.sorting_worker = None
        
        # Configuration du thème noir et blanc
        self.setup_dark_theme()
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(30, 30, 30, 30)
        
        # Titre
        title_label = QLabel("📸 Photo Sorter")
        title_label.setAlignment(Qt.AlignCenter)
        title_font = QFont()
        title_font.setPointSize(28)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("""
            color: white;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        """)
        main_layout.addWidget(title_label)
        
        # Sous-titre
        subtitle_label = QLabel("Tri automatique de photos par focale")
        subtitle_label.setAlignment(Qt.AlignCenter)
        subtitle_font = QFont()
        subtitle_font.setPointSize(13)
        subtitle_label.setFont(subtitle_font)
        subtitle_label.setStyleSheet("""
            color: #CCCCCC;
            margin-bottom: 20px;
            font-weight: 400;
            letter-spacing: 0.5px;
        """)
        main_layout.addWidget(subtitle_label)
        
        # Séparateur stylisé
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 transparent, stop:0.5 #707070, stop:1 transparent);
            height: 2px;
            margin: 10px 0px;
        """)
        main_layout.addWidget(separator)
        
        # Section répertoire source
        source_group = self.create_input_group(
            "Répertoire source",
            "Sélectionnez le dossier contenant vos photos",
            "Parcourir..."
        )
        main_layout.addWidget(source_group)
        
        # Section répertoire de destination
        dest_group = self.create_input_group(
            "Répertoire de destination",
            "Nom du dossier de destination pour les photos triées",
            "Parcourir..."
        )
        main_layout.addWidget(dest_group)
        
        # Bouton de tri
        self.sort_button = QPushButton("🚀 Lancer le tri")
        self.sort_button.setMinimumHeight(60)
        self.sort_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4A4A4A, stop:1 #3A3A3A);
                border: 3px solid #606060;
                border-radius: 12px;
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding: 15px;
                text-transform: uppercase;
                letter-spacing: 2px;
                margin: 10px 0px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #5A5A5A, stop:1 #4A4A4A);
                border: 3px solid #808080;
                transform: translateY(-2px);
                box-shadow: 0 4px 8px rgba(0,0,0,0.3);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #2A2A2A, stop:1 #3A3A3A);
                border: 3px solid #404040;
                transform: translateY(1px);
            }
            QPushButton:disabled {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1A1A1A, stop:1 #151515);
                border: 3px solid #303030;
                color: #666666;
            }
        """)
        self.sort_button.clicked.connect(self.start_sorting)
        main_layout.addWidget(self.sort_button)
        
        # Barre de progression
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #505050;
                border-radius: 10px;
                text-align: center;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1A1A1A, stop:1 #0F0F0F);
                color: white;
                font-weight: 600;
                font-size: 11px;
                height: 25px;
                margin: 5px 0px;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #707070, stop:1 #606060);
                border-radius: 8px;
                margin: 2px;
            }
        """)
        main_layout.addWidget(self.progress_bar)
        
        # Zone de logs
        self.log_text = QTextEdit()
        self.log_text.setMaximumHeight(180)
        self.log_text.setStyleSheet("""
            QTextEdit {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1A1A1A, stop:1 #0F0F0F);
                border: 2px solid #505050;
                border-radius: 10px;
                color: #E0E0E0;
                font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
                font-size: 11px;
                font-weight: 500;
                padding: 15px;
                selection-background-color: #555555;
                line-height: 1.4;
            }
            QTextEdit:focus {
                border: 2px solid #707070;
            }
        """)
        self.log_text.setReadOnly(True)
        main_layout.addWidget(self.log_text)
        
        # Espaceur en bas
        spacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)
        main_layout.addItem(spacer)
        
        # Initialisation
        self.log("🎉 Application Photo Sorter démarrée")
        self.log("📋 Sélectionnez un répertoire source et un répertoire de destination")
        self.log("💡 Conseil: Utilisez des photos avec métadonnées EXIF pour un tri optimal")
    
    def setup_dark_theme(self):
        """Configure le thème sombre moderne de l'application"""
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0F0F0F, stop:1 #1A1A1A);
                color: white;
            }
            QWidget {
                background: transparent;
                color: white;
            }
            QLabel {
                color: white;
                font-weight: 500;
            }
            QLineEdit {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #2A2A2A, stop:1 #1E1E1E);
                border: 2px solid #404040;
                border-radius: 8px;
                color: white;
                padding: 12px 16px;
                font-size: 13px;
                font-weight: 500;
                selection-background-color: #555555;
            }
            QLineEdit:focus {
                border: 2px solid #707070;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #303030, stop:1 #252525);
            }
            QLineEdit:hover {
                border: 2px solid #606060;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #3A3A3A, stop:1 #2A2A2A);
                border: 2px solid #505050;
                border-radius: 8px;
                color: white;
                padding: 10px 20px;
                font-size: 12px;
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4A4A4A, stop:1 #3A3A3A);
                border: 2px solid #707070;
                transform: translateY(-1px);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1A1A1A, stop:1 #2A2A2A);
                border: 2px solid #404040;
                transform: translateY(1px);
            }
            QPushButton:disabled {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1A1A1A, stop:1 #151515);
                border: 2px solid #303030;
                color: #666666;
            }
            QProgressBar {
                border: 2px solid #505050;
                border-radius: 8px;
                text-align: center;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1A1A1A, stop:1 #0F0F0F);
                color: white;
                font-weight: 600;
                font-size: 11px;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #707070, stop:1 #606060);
                border-radius: 6px;
                margin: 2px;
            }
            QTextEdit {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1A1A1A, stop:1 #0F0F0F);
                border: 2px solid #505050;
                border-radius: 8px;
                color: #E0E0E0;
                font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
                font-size: 11px;
                font-weight: 500;
                padding: 12px;
                selection-background-color: #555555;
            }
            QTextEdit:focus {
                border: 2px solid #707070;
            }
            QScrollBar:vertical {
                background: #1A1A1A;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background: #505050;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #707070;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            QFrame {
                background: transparent;
            }
        """)
    
    def create_input_group(self, title: str, placeholder: str, button_text: str) -> QWidget:
        """
        Crée un groupe d'input avec titre, champ de texte et bouton
        
        Args:
            title: Titre du groupe
            placeholder: Texte d'aide pour le champ
            button_text: Texte du bouton
            
        Returns:
            QWidget: Widget du groupe
        """
        group_widget = QWidget()
        layout = QVBoxLayout(group_widget)
        layout.setSpacing(12)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Titre avec icône
        icon_map = {
            "Répertoire source": "📁",
            "Répertoire de destination": "📂"
        }
        icon = icon_map.get(title, "📄")
        title_label = QLabel(f"{icon} {title}")
        title_font = QFont()
        title_font.setPointSize(13)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("""
            color: white;
            font-weight: 600;
            margin-bottom: 5px;
            text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
        """)
        layout.addWidget(title_label)
        
        # Layout horizontal pour le champ et le bouton
        input_layout = QHBoxLayout()
        input_layout.setSpacing(12)
        
        # Champ de texte
        text_edit = QLineEdit()
        text_edit.setPlaceholderText(placeholder)
        text_edit.setMinimumHeight(45)
        text_edit.setStyleSheet("""
            QLineEdit {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #2A2A2A, stop:1 #1E1E1E);
                border: 2px solid #404040;
                border-radius: 10px;
                color: white;
                padding: 12px 16px;
                font-size: 13px;
                font-weight: 500;
                selection-background-color: #555555;
            }
            QLineEdit:focus {
                border: 2px solid #707070;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #303030, stop:1 #252525);
            }
            QLineEdit:hover {
                border: 2px solid #606060;
            }
        """)
        input_layout.addWidget(text_edit)
        
        # Bouton avec icône
        browse_button = QPushButton(f"🔍 {button_text}")
        browse_button.setMinimumHeight(45)
        browse_button.setMaximumWidth(140)
        browse_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #3A3A3A, stop:1 #2A2A2A);
                border: 2px solid #505050;
                border-radius: 10px;
                color: white;
                padding: 10px 16px;
                font-size: 12px;
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4A4A4A, stop:1 #3A3A3A);
                border: 2px solid #707070;
                transform: translateY(-1px);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1A1A1A, stop:1 #2A2A2A);
                border: 2px solid #404040;
                transform: translateY(1px);
            }
        """)
        browse_button.clicked.connect(lambda: self.browse_directory(text_edit))
        input_layout.addWidget(browse_button)
        
        layout.addLayout(input_layout)
        
        # Stocker la référence au champ de texte
        if title == "Répertoire source":
            self.source_edit = text_edit
        else:
            self.dest_edit = text_edit
        
        return group_widget
    
    def browse_directory(self, line_edit: QLineEdit):
        """
        Ouvre un dialogue de sélection de répertoire
        
        Args:
            line_edit: Champ de texte à mettre à jour
        """
        directory = QFileDialog.getExistingDirectory(
            self,
            "Sélectionner un répertoire",
            str(Path.home()),
            QFileDialog.ShowDirsOnly
        )
        
        if directory:
            line_edit.setText(directory)
    
    def log(self, message: str):
        """
        Ajoute un message dans la zone de logs
        
        Args:
            message: Message à afficher
        """
        self.log_text.append(f"[INFO] {message}")
        # Auto-scroll vers le bas
        self.log_text.verticalScrollBar().setValue(
            self.log_text.verticalScrollBar().maximum()
        )
    
    def validate_inputs(self) -> tuple[Optional[Path], Optional[Path]]:
        """
        Valide les entrées utilisateur
        
        Returns:
            tuple: (source_dir, dest_dir) ou (None, None) si invalide
        """
        source_path = self.source_edit.text().strip()
        dest_path = self.dest_edit.text().strip()
        
        if not source_path:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un répertoire source")
            return None, None
        
        if not dest_path:
            QMessageBox.warning(self, "Erreur", "Veuillez sélectionner un répertoire de destination")
            return None, None
        
        source_dir = Path(source_path)
        dest_dir = Path(dest_path)
        
        if not source_dir.exists():
            QMessageBox.warning(self, "Erreur", "Le répertoire source n'existe pas")
            return None, None
        
        if not source_dir.is_dir():
            QMessageBox.warning(self, "Erreur", "Le chemin source n'est pas un répertoire")
            return None, None
        
        return source_dir, dest_dir
    
    def start_sorting(self):
        """Démarre le processus de tri"""
        source_dir, dest_dir = self.validate_inputs()
        if not source_dir or not dest_dir:
            return
        
        # Confirmation
        reply = QMessageBox.question(
            self,
            "Confirmation",
            f"Trier les photos du répertoire:\n{source_dir}\n\nVers le répertoire:\n{dest_dir}\n\nContinuer ?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply != QMessageBox.Yes:
            return
        
        # Désactiver l'interface
        self.sort_button.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Mode indéterminé
        
        # Nettoyer les logs
        self.log_text.clear()
        self.log("🚀 Démarrage du tri des photos...")
        
        # Créer et démarrer le thread de travail
        self.sorting_worker = SortingWorker(source_dir, dest_dir)
        self.sorting_worker.progress_updated.connect(self.log)
        self.sorting_worker.finished.connect(self.sorting_finished)
        self.sorting_worker.error.connect(self.sorting_error)
        self.sorting_worker.start()
    
    def sorting_finished(self, result: dict):
        """
        Appelé quand le tri est terminé
        
        Args:
            result: Résultats du tri
        """
        # Réactiver l'interface
        self.sort_button.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        if result['success']:
            self.log(f"✅ {result['message']}")
            self.log(f"📊 Statistiques du tri:")
            self.log(f"   📸 Photos totales: {result['total_photos']}")
            self.log(f"   ✅ Photos copiées: {result['copied_photos']}")
            self.log(f"   ⚠️ Photos ignorées: {result['ignored_photos']}")
            
            if result['focal_groups']:
                self.log(f"📁 Groupes de focales créés:")
                for focal, count in result['focal_groups'].items():
                    self.log(f"   📂 {focal}: {count} photo(s)")
            
            QMessageBox.information(
                self,
                "Succès",
                f"Tri terminé avec succès!\n\n{result['message']}"
            )
        else:
            self.log(f"❌ {result['message']}")
            QMessageBox.warning(
                self,
                "Erreur",
                result['message']
            )
    
    def sorting_error(self, error_message: str):
        """
        Appelé en cas d'erreur lors du tri
        
        Args:
            error_message: Message d'erreur
        """
        # Réactiver l'interface
        self.sort_button.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        self.log(f"❌ Erreur: {error_message}")
        QMessageBox.critical(
            self,
            "Erreur",
            f"Une erreur est survenue lors du tri:\n{error_message}"
        )


def main():
    """Point d'entrée principal de l'application"""
    app = QApplication(sys.argv)
    
    # Configuration de l'application
    app.setApplicationName("Photo Sorter")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("Photo Sorter")
    
    # Création et affichage de la fenêtre principale
    window = PhotoSorterGUI()
    window.show()
    
    # Exécution de l'application
    sys.exit(app.exec())


if __name__ == "__main__":
    main() 