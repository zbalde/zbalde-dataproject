# Documentation du Projet

## Architecture

Le projet suit une architecture modulaire :

```
src/
├── translator/          # Logique de traduction
├── dictionary/          # Gestion du dictionnaire local
├── utils/              # Utilitaires (console, fichiers)
└── main.py            # Point d'entrée
```

## Modules

### FrenchEnglishTranslator
Classe principale gérant la traduction hybride.

**Méthodes principales :**
- `translate(text)` : Traduit un texte
- `translate_with_argos(text)` : Traduction via Argos
- `_install_argos_models()` : Installation des modèles

### LocalDictionary
Gestionnaire du dictionnaire local.

**Méthodes principales :**
- `get_translation(text)` : Récupère une traduction
- `add_translation(fr, en)` : Ajoute une traduction
- `search_translations(query)` : Recherche dans le dictionnaire

### ConsoleInterface
Interface utilisateur en ligne de commande.

**Méthodes principales :**
- `run()` : Lance l'interface
- `process_command(input)` : Traite les commandes
- `display_help()` : Affiche l'aide

## Utilisation

### Installation
```bash
pip install -r requirements.txt
```

### Lancement
```bash
python src/main.py
```

### API
```python
from src.translator import FrenchEnglishTranslator

translator = FrenchEnglishTranslator()
translation, source = translator.translate("Bonjour")
print(f"{translation} (source: {source})")
```

## Tests

```bash
python -m pytest tests/
```
