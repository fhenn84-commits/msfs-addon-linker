#!/usr/bin/env python3
# Réglages de l'Addon Linker, enregistrés dans ~/.config/addon-linker/config.json
import json
import os

DOSSIER = os.path.expanduser("~/.config/addon-linker")
FICHIER = os.path.join(DOSSIER, "config.json")

PAR_DEFAUT = {
    "community": "/mnt/GamesStor/Microsoft Flight Simulator/Packages/Community",
    "stock": "/mnt/GamesStor/MSFS_Addons_Stock",
    "lettre_windows": "E:",
}


def charger():
    reglages = dict(PAR_DEFAUT)
    try:
        with open(FICHIER, encoding="utf-8") as f:
            reglages.update(json.load(f))
    except (OSError, ValueError):
        pass
    return reglages


def enregistrer(reglages):
    os.makedirs(DOSSIER, exist_ok=True)
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(reglages, f, indent=2, ensure_ascii=False)



FICHIER_CATEGORIES = os.path.join(DOSSIER, "categories.json")


def charger_categories():
    try:
        with open(FICHIER_CATEGORIES, encoding="utf-8") as f:
            donnees = json.load(f)
        if isinstance(donnees, dict):
            return donnees
    except (OSError, ValueError):
        pass
    return {}


def enregistrer_categories(categories):
    os.makedirs(DOSSIER, exist_ok=True)
    with open(FICHIER_CATEGORIES, "w", encoding="utf-8") as f:
        json.dump(categories, f, indent=2, ensure_ascii=False)
