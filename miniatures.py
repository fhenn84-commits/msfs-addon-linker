#!/usr/bin/env python3
# Recherche de la miniature (thumbnail) d'un mod.
import os

import moteur

EXTENSIONS = (".jpg", ".jpeg", ".png")
PROFONDEUR_MAX = 6      # niveaux explorés à l'intérieur d'un mod
DOSSIERS_MAX = 400      # limite de sécurité pour les très gros mods


def _choisir(racine, noms, grande=False):
    # Petite image pour le tableau (thumbnail_small de préférence),
    # grande image pour le zoom (thumbnail de préférence). Casse ignorée.
    petite = normale = autre = None
    for nom in noms:
        base, extension = os.path.splitext(nom.lower())
        if extension not in EXTENSIONS:
            continue
        chemin = os.path.join(racine, nom)
        if base == "thumbnail_small":
            petite = chemin
        elif base == "thumbnail":
            normale = chemin
        elif base.startswith("thumbnail"):
            autre = chemin
    if grande:
        return normale or autre or petite
    return petite or normale or autre


def _noms_fichiers(dossier):
    try:
        return [e.name for e in os.scandir(dossier) if e.is_file()]
    except OSError:
        return []


def trouver_miniature(chemin_mod, grande=False):
    # 1) ContentInfo (cas le plus courant, rapide).
    contentinfo = moteur.trouver_sous_dossier(chemin_mod, "ContentInfo")
    if contentinfo:
        dossiers = [contentinfo]
        try:
            dossiers += [e.path for e in os.scandir(contentinfo) if e.is_dir()]
        except OSError:
            pass
        for dossier in dossiers:
            image = _choisir(dossier, _noms_fichiers(dossier), grande)
            if image:
                return image
    # 2) Exploration limitée de l'intérieur du mod (livrées : texture.xxx, etc.).
    niveau_base = len(chemin_mod.rstrip(os.sep).split(os.sep))
    visites = 0
    for racine, dossiers, fichiers in os.walk(chemin_mod):
        visites += 1
        if visites > DOSSIERS_MAX:
            break
        niveau = len(racine.rstrip(os.sep).split(os.sep)) - niveau_base
        if niveau >= PROFONDEUR_MAX:
            dossiers[:] = []
        image = _choisir(racine, fichiers, grande)
        if image:
            return image
    return None


if __name__ == "__main__":
    mods = moteur.lister_mods()
    trouvees = {m["nom"]: trouver_miniature(m["chemin"]) for m in mods}
    avec = [nom for nom, image in trouvees.items() if image]
    print("Mods avec miniature :", len(avec), "sur", len(mods))
