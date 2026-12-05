#!/usr/bin/env python3
# Essai : créer une jonction Windows depuis Linux (dossier vide + données de redirection).
import os
import struct

LETTRE = "E:"                # lettre du disque vue par Windows
MONTAGE = "/mnt/GamesStor"   # point de montage Linux du même disque


def donnees_jonction(cible_windows):
    substitut = ("\\??\\" + cible_windows + "\\").encode("utf-16-le")
    affiche = cible_windows.encode("utf-16-le")
    chemins = substitut + b"\x00\x00" + affiche + b"\x00\x00"
    corps = struct.pack("<HHHH", 0, len(substitut), len(substitut) + 2, len(affiche)) + chemins
    return struct.pack("<IHH", 0xA0000003, len(corps), 0) + corps


def creer_jonction(lien, cible):
    relatif = os.path.relpath(cible, MONTAGE).replace("/", "\\")
    cible_windows = LETTRE + "\\" + relatif
    os.mkdir(lien)
    try:
        os.setxattr(lien, "system.ntfs_reparse_data",
                    donnees_jonction(cible_windows), follow_symlinks=False)
    except OSError:
        os.rmdir(lien)
        raise
    print("Jonction créée vers", cible_windows)


creer_jonction(
    "/mnt/GamesStor/TestCommunity/A320NEO_AIR_AUSTRAL2_SFX",
    "/mnt/GamesStor/MSFS_Addons_Stock/A320NEO_AIR_AUSTRAL2_SFX",
)
