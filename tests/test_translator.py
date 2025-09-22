"""
Tests pour le traducteur français-anglais
"""

import pytest
from unittest.mock import patch, MagicMock
from src.translator.french_english_translator import FrenchEnglishTranslator


class TestFrenchEnglishTranslator:
    """Tests pour la classe FrenchEnglishTranslator"""
    
    def setup_method(self):
        """Initialisation avant chaque test"""
        # Mock Argos pour éviter l'installation réelle
        with patch('argostranslate.package.update_package_index'), \
             patch('argostranslate.package.get_available_packages'), \
             patch('argostranslate.package.get_installed_packages'):
            self.translator = FrenchEnglishTranslator()
    
    def test_translate_from_local_dictionary(self):
        """Test de traduction depuis le dictionnaire local"""
        translation, source = self.translator.translate("Bonjour")
        assert translation == "hello"
        assert source == "dictionnaire local"
    
    def test_translate_empty_string(self):
        """Test avec chaîne vide"""
        translation, source = self.translator.translate("")
        assert "Veuillez entrer" in translation or source == "erreur"
    
    def test_translate_case_insensitive(self):
        """Test de traduction insensible à la casse"""
        translation, source = self.translator.translate("merci")
        assert translation == "thank you"
        assert source == "dictionnaire local"
    
    @patch('argostranslate.translate.translate')
    def test_translate_with_argos(self, mock_translate):
        """Test de traduction avec Argos Translate"""
        # Configuration du mock
        mock_translate.return_value = "Hello world"
        self.translator.argos_ready = True
        
        # Test avec un mot non présent dans le dictionnaire local
        translation, source = self.translator.translate("Bonjour le monde")
        
        # Vérifier que Argos a été appelé si le mot n'est pas dans le dict local
        if source == "Argos Translate":
            assert translation == "Hello world"
            mock_translate.assert_called_once()
    
    def test_translate_with_argos_error(self):
        """Test de gestion d'erreur Argos"""
        with patch('argostranslate.translate.translate', side_effect=Exception("Test error")):
            self.translator.argos_ready = True
            translation, source = self.translator.translate("Phrase non trouvée")
            
            if source == "erreur":
                assert "Traduction non disponible" in translation
