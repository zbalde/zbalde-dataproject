
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translator.french_english_translator import FrenchEnglishTranslator
from dictionary.local_dictionary import LocalDictionary
from utils.console import ConsoleInterface


def main():

    print("🇫🇷➡️🇬🇧 Traducteur Français-Anglais")
    print("=" * 50)
    

    translator = FrenchEnglishTranslator()
    
    console = ConsoleInterface(translator)
    console.run()


if __name__ == "__main__":
    main()
