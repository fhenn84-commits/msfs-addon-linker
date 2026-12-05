# MSFS Addon Linker (Linux)

Outil graphique (Python + GTK 3) pour gérer les mods de **Microsoft Flight Simulator 2020** sous Linux, sur le modèle du *MSFS Addons Linker* de bad2000 (Windows).

## Principe

Le dossier `Community` de MSFS est sur un disque **NTFS**. L'outil déplace les mods hors de `Community`, vers un **dossier de stockage** rangé en sous-dossiers par catégorie, et les remplace par des **jonctions Windows** (créées depuis Linux avec ntfs-3g). MSFS (via Proton) les lit normalement, et elles sont aussi reconnues par Windows et par le Linker de bad2000.

## Fonctionnalités

- Liste de tous les mods avec miniature (agrandie au double-clic ou au survol, délai réglable).
- Activer / désactiver un mod d'une case à cocher.
- Déplacer des mods vers le stock en laissant un lien dans Community.
- Catégories déduites des `manifest.json` et du contenu des dossiers, modifiables à la main (le dossier du stock suit).
- Filtres : mot-clé multi-mots, catégories et états à choix multiples.
- Mods non déplaçables (PMDG, FlyByWire… et choix de l'utilisateur), avec dérogation à ses risques dans les paramètres.
- Livrées PMDG rangées à l'intérieur des dossiers `pmdg-aircraft-*-liveries` : gérées une par une.

## Prérequis

- Linux (testé sur Linux Mint 22.3 Cinnamon), Python 3.12 et GTK 3 :
  `sudo apt install python3-gi gir1.2-gtk-3.0`
- Le disque NTFS qui contient `Community` **et** le stock, monté avec ntfs-3g (type `fuseblk`).
- MSFS 2020 (MSFS 2024 non testé).

## Lancement

```
git clone https://github.com/VOTRE_COMPTE/msfs-addon-linker.git
cd msfs-addon-linker
python3 gui.py
```

Un modèle de lanceur pour le menu Linux et une icône sont dans `extras/`.

## Premier réglage

Onglet **Paramètres** : dossier Community, dossier de stockage, et lettre du disque vue par Windows (par exemple `E:`). Les réglages sont enregistrés dans `~/.config/addon-linker/`.

## Avertissement

Cet outil déplace des dossiers de mods. Utilisation à vos risques et périls : faites une sauvegarde avant de déplacer beaucoup de mods.

## Pour contribuer ou reprendre le projet

Voir `CONTEXT.md` (architecture, découvertes techniques, état et liste de tâches).
