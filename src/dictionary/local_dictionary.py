"""
Dictionnaire local français-anglais
"""

from typing import Dict, Optional, List


class LocalDictionary:
    """
    Gestionnaire du dictionnaire local français-anglais
    """
    
    def __init__(self):
        """Initialise le dictionnaire avec des expressions courantes"""
        self._dictionary = {
            "Bonjour": "hello",
            "Comment tu vas?": "how are you?",
            "Comment allez-vous?": "how are you?",
            "Merci": "thank you",
            "Au revoir": "goodbye",
            "S'il vous plaît": "please",
            "Oui": "yes",
            "Non": "no",
            "Excusez-moi": "excuse me",
            "Je ne comprends pas": "I do not understand",
            "Pouvez-vous répéter?": "can you repeat?",
            "Pardon": "sorry",
            "Comment": "how",
            "Quoi": "what",
            "Où": "where",
            "Quand": "when",
            "Pourquoi": "why",
            "Qui": "who",
            "Bonne nuit": "good night",
            "Bonne journée": "have a good day"
        }
    
    def get_translation(self, french_text: str) -> Optional[str]:
        """
        Récupère la traduction d'un texte français
        
        Args:
            french_text: Texte français à traduire
            
        Returns:
            Optional[str]: Traduction anglaise si trouvée, None sinon
        """
        # Recherche exacte
        if french_text in self._dictionary:
            return self._dictionary[french_text]
        
        # Recherche insensible à la casse
        for key, value in self._dictionary.items():
            if key.lower() == french_text.lower():
                return value
        
        return None
    
    def add_translation(self, french: str, english: str) -> None:
        """
        Ajoute une nouvelle traduction au dictionnaire
        
        Args:
            french: Texte français
            english: Traduction anglaise
        """
        self._dictionary[french] = english
    
    def get_all_translations(self) -> Dict[str, str]:
        """
        Récupère toutes les traductions du dictionnaire
        
        Returns:
            Dict[str, str]: Dictionnaire complet
        """
        return self._dictionary.copy()
    
    def search_translations(self, query: str) -> List[tuple]:
        """
        Recherche des traductions contenant le terme de recherche
        
        Args:
            query: Terme à rechercher
            
        Returns:
            List[tuple]: Liste de tuples (français, anglais) correspondants
        """
        results = []
        query_lower = query.lower()
        
        for french, english in self._dictionary.items():
            if (query_lower in french.lower() or 
                query_lower in english.lower()):
                results.append((french, english))
        
        return results
    
    def size(self) -> int:
        """
        Retourne le nombre d'entrées dans le dictionnaire
        
        Returns:
            int: Nombre d'entrées
        """
        return len(self._dictionary)
