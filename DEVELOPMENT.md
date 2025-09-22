# Configuration de développement

## Scripts de développement

### Lancer le programme principal
```bash
python src/main.py
```

### Exécuter les tests
```bash
python -m pytest tests/ -v
```

### Formater le code
```bash
python -m black src/ tests/
```

### Vérifier le style
```bash
python -m flake8 src/ tests/
```

### Vérification des types
```bash
python -m mypy src/
```

## Structure du projet

```
zbalde-dataproject/
├── .venv/                 # Environnement virtuel Python
├── src/                   # Code source principal
│   ├── translator/        # Module de traduction
│   │   ├── __init__.py
│   │   └── french_english_translator.py
│   ├── dictionary/        # Module dictionnaire
│   │   ├── __init__.py
│   │   └── local_dictionary.py
│   ├── utils/            # Utilitaires
│   │   ├── __init__.py
│   │   ├── console.py
│   │   └── file_handler.py
│   ├── __init__.py
│   └── main.py           # Point d'entrée
├── data/                 # Données
│   └── dictionary_extended.json
├── tests/                # Tests unitaires
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_local_dictionary.py
│   └── test_translator.py
├── docs/                 # Documentation
│   └── README.md
├── requirements.txt      # Dépendances Python
├── .gitignore           # Fichiers à ignorer par Git
└── README.md            # Documentation principale
```

## Fonctionnalités implémentées

✅ **Architecture modulaire** - Code organisé en modules
✅ **Traducteur hybride** - Dictionnaire local + Argos Translate
✅ **Interface console** - Interface utilisateur complète
✅ **Tests unitaires** - Tests avec pytest
✅ **Documentation** - README et documentation technique
✅ **Gestion des erreurs** - Gestion robuste des exceptions
✅ **Configuration Python** - Environnement virtuel configuré
