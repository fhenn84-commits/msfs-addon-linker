#!/usr/bin/env python3
# Lit les manifest.json de Community et du dossier de stockage (lecture seule).
import json
import os
from collections import Counter

COMMUNITY = "/mnt/GamesStor/Microsoft Flight Simulator/Packages/Community"
STOCK = "/mnt/GamesStor/MSFS_Addons_Stock"


def lire_manifest(dossier):
    chemin = os.path.join(dossier, "manifest.json")
    try:
        with open(chemin, encoding="utf-8-sig") as f:
            return json.load(f)
    except Exception:
        return None


compte = Counter()
illisibles = []

for racine, etat in ((COMMUNITY, "Community"), (STOCK, "Stock")):
    for nom in sorted(os.listdir(racine), key=str.lower):
        chemin = os.path.join(racine, nom)
        if not os.path.isdir(chemin):
            continue
        manifest = lire_manifest(chemin)
        if manifest is None:
            illisibles.append(etat + " : " + nom)
            continue
        sorte = "lien" if os.path.islink(chemin) else "réel"
        type_contenu = manifest.get("content_type", "inconnu")
        compte[(etat, sorte, type_contenu)] += 1

print("Dossier   Sorte Type de contenu   Nombre")
for (etat, sorte, type_contenu), n in sorted(compte.items()):
    print(f"{etat:9} {sorte:5} {type_contenu:15} {n}")

print()
print("Manifests illisibles ou absents :")
for ligne in illisibles:
    print("  " + ligne)
