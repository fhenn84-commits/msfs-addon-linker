#!/usr/bin/env python3
# Mods non déplaçables : règles automatiques + choix de l'utilisateur.
import json
import os

import config

FICHIER = os.path.join(config.DOSSIER, "proteges.json")
PREFIXES_AUTO = ("pmdg-aircraft-", "flybywire-aircraft-", "flybywire-externaltools-")


def charger():
    try:
        with open(FICHIER, encoding="utf-8") as f:
            donnees = json.load(f)
        return {
            "manuel": list(donnees.get("manuel", [])),
            "debloques": list(donnees.get("debloques", [])),
        }
    except (OSError, ValueError, AttributeError):
        return {"manuel": [], "debloques": []}


def enregistrer(donnees):
    os.makedirs(config.DOSSIER, exist_ok=True)
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(donnees, f, indent=2, ensure_ascii=False)


def est_protege(nom, donnees=None):
    if donnees is None:
        donnees = charger()
    if nom in donnees["manuel"]:
        return True
    if nom in donnees["debloques"]:
        return False
    return "/" not in nom and nom.lower().startswith(PREFIXES_AUTO)


def definir(noms, protege):
    donnees = charger()
    for nom in noms:
        for liste in ("manuel", "debloques"):
            if nom in donnees[liste]:
                donnees[liste].remove(nom)
        donnees["manuel" if protege else "debloques"].append(nom)
    enregistrer(donnees)
