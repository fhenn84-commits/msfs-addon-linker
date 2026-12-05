#!/usr/bin/env python3
# Carte du monde de l'Addon Linker : position des scenery.
# Position automatique (code ICAO dans le nom) ou choisie à la main.
import csv
import json
import os
import re

import config

DOSSIER_EXTRAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extras")
FICHIER_AEROPORTS = os.path.join(DOSSIER_EXTRAS, "aeroports.csv")
IMAGE_CARTE = os.path.join(DOSSIER_EXTRAS, "carte_monde.jpg")
FICHIER_POSITIONS = os.path.join(config.DOSSIER, "positions.json")

_aeroports = None


def aeroports():
    # Dictionnaire {code ICAO: (latitude, longitude, nom)}, chargé une seule fois.
    global _aeroports
    if _aeroports is None:
        _aeroports = {}
        try:
            with open(FICHIER_AEROPORTS, encoding="utf-8", newline="") as f:
                for ligne in csv.DictReader(f):
                    _aeroports[ligne["icao"].upper()] = (
                        float(ligne["lat"]), float(ligne["lon"]), ligne["nom"],
                    )
        except (OSError, ValueError, KeyError):
            pass
    return _aeroports


def position_auto(nom, titre=""):
    # Cherche un code de 4 lettres connu dans le nom du dossier, puis dans le titre.
    base = aeroports()
    for texte in (nom, titre):
        for mot in re.split(r"[^A-Za-z]+", texte):
            if len(mot) == 4 and mot.upper() in base:
                lat, lon, _ = base[mot.upper()]
                return lat, lon, mot.upper()
    return None


def charger_positions():
    # Positions choisies à la main : {nom du mod: [latitude, longitude]}.
    try:
        with open(FICHIER_POSITIONS, encoding="utf-8") as f:
            donnees = json.load(f)
        if isinstance(donnees, dict):
            return donnees
    except (OSError, ValueError):
        pass
    return {}


def enregistrer_positions(positions):
    os.makedirs(config.DOSSIER, exist_ok=True)
    with open(FICHIER_POSITIONS, "w", encoding="utf-8") as f:
        json.dump(positions, f, indent=2, ensure_ascii=False)


def position_de(nom, titre=""):
    # Renvoie (latitude, longitude, origine) : le choix manuel d'abord, sinon
    # le code ICAO trouvé. Renvoie None si le mod n'a pas de position.
    manuel = charger_positions().get(nom)
    if manuel:
        return manuel[0], manuel[1], "manuel"
    return position_auto(nom, titre)


def vers_pixels(lat, lon, largeur, hauteur):
    # Coordonnées géographiques -> point sur l'image (projection plate).
    return (lon + 180.0) / 360.0 * largeur, (90.0 - lat) / 180.0 * hauteur


def vers_coordonnees(x, y, largeur, hauteur):
    # Point de l'image -> (latitude, longitude).
    return 90.0 - y / hauteur * 180.0, x / largeur * 360.0 - 180.0
