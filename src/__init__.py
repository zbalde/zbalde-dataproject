"""
Package principal du traducteur français-anglais
"""

from src.translator import FrenchEnglishTranslator
from src.dictionary import LocalDictionary
from src.utils import ConsoleInterface

__version__ = "1.0.0"
__author__ = "Zainoul Balde"

__all__ = [
    'FrenchEnglishTranslator',
    'LocalDictionary', 
    'ConsoleInterface'
]
