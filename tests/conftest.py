"""
Configuration des tests pytest
"""

import sys
import os

# Ajouter le répertoire src au PYTHONPATH pour les imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
