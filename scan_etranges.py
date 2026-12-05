#!/usr/bin/env python3
# Liste les mods dont le content_type n'est pas un type officiel (lecture seule).
import json
import os

COMMUNITY = "/mnt/GamesStor/Microsoft Flight Simulator/Packages/Community"
STOCK = "/mnt/GamesStor/MSFS_Addons_Stock"
NORMAUX = {"AIRCRAFT", "LIVERY", "SCENERY", "INSTRUMENTS", "MISC", "MOD", "TOOL"}


def lire_manifest(dossier):
    chemin = os.path.join(dossier, "manifest.json")
    try:
        with open(chemin, encoding="utf-8-sig") as f:
            return json.load(f)
    except Exception:
        return None


for racine in (COMMUNITY, STOCK):
    for nom in sorted(os.listdir(racine), key=str.lower):
        chemin = os.path.join(racine, nom)
        if not os.path.isdir(chemin):
            continue
        manifest = lire_manifest(chemin)
        if manifest is None:
            continue
        type_contenu = manifest.get("content_type", "")
        if type_contenu not in NORMAUX:
            titre = manifest.get("title", "")
            print(f"{nom} | type='{type_contenu}' | titre='{titre}'")
