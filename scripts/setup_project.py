#!/usr/bin/env python3
"""
Script d'initialisation du projet Apiculture Smart
"""

from pathlib import Path

def create_structure():
    """Crée la structure complète du projet."""
    base_dirs = [
        "backend/api/routes",
        "backend/core",
        "backend/crud",
        "backend/models",
        "backend/schemas",
        "backend/utils",
        "backend/alembic/versions",
        "backend/tests",
        "mobile_app",
        "docs/tdr",
        "docs/memoire",
        "docs/schemas/bdd",
        "docs/schemas/api",
        "docs/schemas/architecture",
        "docs/api/examples",
        "docs/guides",
        "data/samples",
        "data/exports",
        "data/imports",
        "data/reports",
        "data/qr_codes",
        "scripts",
    ]
    
    for directory in base_dirs:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ Créé: {directory}")
    
    # Créer les fichiers .gitkeep dans les dossiers vides
    empty_dirs = ["mobile_app", "data/exports", "data/qr_codes"]
    for dir_path in empty_dirs:
        (Path(dir_path) / ".gitkeep").touch()

if __name__ == "__main__":
    print("🚀 Initialisation du projet Apiculture Smart...")
    create_structure()
    print("✅ Structure du projet créée avec succès !")
