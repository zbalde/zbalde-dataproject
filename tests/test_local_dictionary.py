"""
Tests pour le dictionnaire local
"""

import pytest
from src.dictionary.local_dictionary import LocalDictionary


class TestLocalDictionary:
    """Tests pour la classe LocalDictionary"""
    
    def setup_method(self):
        """Initialisation avant chaque test"""
        self.dictionary = LocalDictionary()
    
    def test_get_translation_exact_match(self):
        """Test de traduction avec correspondance exacte"""
        result = self.dictionary.get_translation("Bonjour")
        assert result == "hello"
    
    def test_get_translation_case_insensitive(self):
        """Test de traduction insensible à la casse"""
        result = self.dictionary.get_translation("bonjour")
        assert result == "hello"
    
    def test_get_translation_not_found(self):
        """Test avec mot non trouvé"""
        result = self.dictionary.get_translation("inexistant")
        assert result is None
    
    def test_add_translation(self):
        """Test d'ajout d'une nouvelle traduction"""
        self.dictionary.add_translation("Test", "test")
        result = self.dictionary.get_translation("Test")
        assert result == "test"
    
    def test_search_translations(self):
        """Test de recherche dans les traductions"""
        results = self.dictionary.search_translations("Bon")
        assert len(results) > 0
        
        # Vérifier qu'on trouve "Bonjour" et "Bonne nuit"
        french_words = [result[0] for result in results]
        assert "Bonjour" in french_words
        assert "Bonne nuit" in french_words
    
    def test_size(self):
        """Test du nombre d'entrées"""
        size = self.dictionary.size()
        assert size > 0
        
        # Ajouter une entrée et vérifier l'augmentation
        self.dictionary.add_translation("Nouveau", "new")
        new_size = self.dictionary.size()
        assert new_size == size + 1
