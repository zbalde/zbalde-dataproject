from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from translator.french_english_translator import FrenchEnglishTranslator


class ConsoleInterface:
    """
    Interface en ligne de commande pour le traducteur
    """
    
    def __init__(self, translator: 'FrenchEnglishTranslator'):
        """
        Initialise l'interface console
        
        Args:
            translator: Instance du traducteur
        """
        self.translator = translator
    
    def display_welcome(self) -> None:
        """Affiche le message de bienvenue"""
        print("Alimenté par Argos Translate (Open Source) + dictionnaire local")
        print("-" * 50)
        
        # Vérifier l'état d'Argos
        if self.translator.argos_ready:
            print("Votre Traducteur preféfé prêt à l'emploi !")
        else:
            print("⚠️  Fonctionnement en mode dictionnaire local uniquement")
        
        print("-" * 50)
        self.display_help()
        print("-" * 50)
    
    def display_help(self) -> None:
        """Affiche l'aide utilisateur"""
        print("💡 Commandes disponibles :")
        print("   • Tapez un mot ou une phrase en français")
        print("   • 'help' ou 'aide' : afficher cette aide")
        print("   • 'dict' : voir le dictionnaire local")
        print("   • 'search <terme>' : rechercher dans le dictionnaire")
        print("   • 'quit', 'q', 'exit' : quitter le programme")
    
    def display_dictionary(self) -> None:
        """Affiche le contenu du dictionnaire local"""
        print("\n📚 === DICTIONNAIRE LOCAL ===")
        translations = self.translator.local_dict.get_all_translations()
        
        for french, english in translations.items():
            print(f"  {french:<25} → {english}")
        
        print(f"\nTotal : {len(translations)} expressions")
    
    def search_dictionary(self, query: str) -> None:
        """
        Recherche dans le dictionnaire local
        
        Args:
            query: Terme à rechercher
        """
        results = self.translator.local_dict.search_translations(query)
        
        if results:
            print(f"\n🔍 Résultats pour '{query}' :")
            for french, english in results:
                print(f"  {french:<25} → {english}")
        else:
            print(f"❌ Aucun résultat trouvé pour '{query}'")
    
    def process_command(self, user_input: str) -> bool:
        """
        Traite une commande utilisateur
        
        Args:
            user_input: Entrée utilisateur
            
        Returns:
            bool: False si l'utilisateur veut quitter, True sinon
        """
        user_input = user_input.strip()
        
        # Commandes de sortie
        if user_input.lower() in ['quit', 'quitter', 'exit', 'q']:
            print("Au revoir ! 👋")
            return False
        
        # Commande d'aide
        elif user_input.lower() in ['help', 'aide', '?']:
            print("\n📖 === AIDE ===")
            print("Ce traducteur utilise deux sources :")
            print("1. 📚 Dictionnaire local (expressions courantes)")
            print("2. 🤖 Argos Translate (IA open source)")
            print()
            self.display_help()
            return True
        
        # Affichage du dictionnaire
        elif user_input.lower() in ['dict', 'dictionnaire']:
            self.display_dictionary()
            return True
        
        # Recherche dans le dictionnaire
        elif user_input.lower().startswith('search '):
            query = user_input[7:].strip()
            if query:
                self.search_dictionary(query)
            else:
                print("❌ Veuillez spécifier un terme à rechercher")
            return True
        
        # Entrée vide
        elif not user_input:
            print("⚠️  Veuillez entrer un mot ou une phrase.")
            return True
        
        # Traduction
        else:
            translation, source = self.translator.translate(user_input)
            
            if source == "erreur":
                print(f"❌ Désolé, impossible de traduire '{user_input}'.")
            else:
                print(f"🇬🇧 ➤ {translation}")
                print(f"   📍 Source: {source}")
            
            return True
    
    def run(self) -> None:
        """Lance l'interface console principale"""
        self.display_welcome()
        
        while True:
            try:
                user_input = input("\n🇫🇷 ➤ ")
                
                if not self.process_command(user_input):
                    break
                    
            except KeyboardInterrupt:
                print("\n\n👋 Programme interrompu par l'utilisateur. Au revoir !")
                break
            except EOFError:
                print("\n\n👋 Fin de saisie détectée. Au revoir !")
                break
            except Exception as e:
                print(f"❌ Erreur inattendue : {e}")
                print("Continuons...")
