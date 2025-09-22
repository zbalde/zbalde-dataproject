"""
Module utilitaire pour la gestion des fichiers
"""

import json
import os
from typing import Dict, Any, Optional


def load_json_file(file_path: str) -> Optional[Dict[str, Any]]:
    """
    Charge un fichier JSON
    
    Args:
        file_path: Chemin vers le fichier JSON
        
    Returns:
        Optional[Dict[str, Any]]: Contenu du fichier ou None si erreur
    """
    try:
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        return None
    except Exception as e:
        print(f"❌ Erreur lors du chargement du fichier {file_path}: {e}")
        return None


def save_json_file(data: Dict[str, Any], file_path: str) -> bool:
    """
    Sauvegarde des données dans un fichier JSON
    
    Args:
        data: Données à sauvegarder
        file_path: Chemin de destination
        
    Returns:
        bool: True si succès, False sinon
    """
    try:
        # Créer le dossier parent si nécessaire
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"❌ Erreur lors de la sauvegarde du fichier {file_path}: {e}")
        return False


def ensure_directory_exists(directory_path: str) -> bool:
    """
    S'assure qu'un dossier existe, le crée si nécessaire
    
    Args:
        directory_path: Chemin du dossier
        
    Returns:
        bool: True si le dossier existe ou a été créé
    """
    try:
        os.makedirs(directory_path, exist_ok=True)
        return True
    except Exception as e:
        print(f"❌ Erreur lors de la création du dossier {directory_path}: {e}")
        return False
