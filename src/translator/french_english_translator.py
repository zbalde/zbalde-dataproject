
from typing import Tuple, Optional
import argostranslate.package
import argostranslate.translate
from src.dictionary.local_dictionary import LocalDictionary


class FrenchEnglishTranslator:
   
    
    def __init__(self):
        
        self.local_dict = LocalDictionary()
        self.argos_ready = False
        self._install_argos_models()
    
    def _install_argos_models(self) -> bool:
       
        try:
            
            argostranslate.package.update_package_index()  # Met à jour la liste des packages disponibles
            
            
            available_packages = argostranslate.package.get_available_packages()  # Recherche le package français vers anglais
            package_to_install = None
            
            for package in available_packages:
                if package.from_code == "fr" and package.to_code == "en":
                    package_to_install = package
                    break
            
           
            if package_to_install:       # Installe le package s'il n'est pas déjà installé
                installed_packages = argostranslate.package.get_installed_packages()
                is_installed = any(
                    pkg.from_code == "fr" and pkg.to_code == "en" 
                    for pkg in installed_packages
                )
                
                if not is_installed:
                    print("📥 Installation du modèle de traduction français-anglais...")
                    argostranslate.package.install_from_path(package_to_install.download())
                    print("✅ Modèle installé avec succès !")
                
                self.argos_ready = True
                return True
            
        except Exception as e:
            print(f"❌ Erreur lors de l'installation des modèles : {e}")
            return False
        
        return False
    
    def translate_with_argos(self, text: str, source_lang: str = "fr", target_lang: str = "en") -> str:
        """
        Traduit un texte avec Argos Translate
        
        Args:
            text: Texte à traduire
            source_lang: Code de la langue source
            target_lang: Code de la langue cible
            
        Returns:
            str: Texte traduit ou message d'erreur
        """
        if not self.argos_ready:
            return "Erreur : Modèles Argos non disponibles"
        
        try:
            if not text.strip():
                return "Erreur : Texte vide"
            
            translation = argostranslate.translate.translate(text, source_lang, target_lang)
            return translation
            
        except Exception as e:
            return f"Erreur de traduction : {str(e)}"
    
    def translate(self, text: str) -> Tuple[str, str]:
        """
        Traduit un texte en utilisant d'abord le dictionnaire local,
        puis Argos Translate si le mot n'est pas trouvé
        
        Args:
            text: Texte à traduire
            
        Returns:
            Tuple[str, str]: (traduction, source)
        """
        # Nettoyage du texte
        text = text.strip()
        
        # Recherche dans le dictionnaire local
        local_translation = self.local_dict.get_translation(text)
        if local_translation:
            return local_translation, "dictionnaire local"
        
        # Si pas trouvé, utiliser Argos Translate
        argos_translation = self.translate_with_argos(text)
        
        # Vérifier si la traduction Argos a réussi
        if argos_translation.startswith("Erreur"):
            return "Traduction non disponible", "erreur"
        
        return argos_translation, "Argos Translate"
