# Contexte du projet MSFS Addon Linker (Linux)

À lire en premier dans une nouvelle conversation avec Claude.

## 1. Objectif

Outil GTK pour MSFS 2020 sous Linux, inspiré du *MSFS Addons Linker 2020/2024* de bad2000 (flightsim.to). Les mods sont déplacés hors du dossier Community (disque NTFS) vers un stock rangé par catégories, et remplacés par des liens, activables et désactivables à la demande. Compatibilité visée avec le Linker de bad2000 sous Windows. MSFS 2024 : non possédé, donc non testable.

Demandes initiales encore à traiter : carte du monde pour les scenery (voir §7).

## 2. Utilisateur et façon de travailler

- Francophone, débutant en code : expliquer simplement.
- Avancer étape par étape, UNE étape à la fois. Pour chaque outil à utiliser, dire où le télécharger et comment l'installer sous Linux (apt de préférence).
- Il édite avec `xed` (éditeur de Linux Mint) en collant le code, lance avec `python3 ~/addon-linker/gui.py` ou le lanceur du menu, et colle les sorties du terminal ou des captures d'écran.
- Son crédit d'utilisation est limité : réponses courtes ; ne pas redonner un fichier entier quand une modification ciblée suffit (indiquer le texte exact à chercher et son remplacement) ; ne pas résumer la conversation ; demander à voir un fichier du dépôt plutôt que de le deviner.
- Il aime avoir des tests concrets à faire après chaque étape.

## 3. Environnement

- Linux Mint 22.3 Cinnamon, Python 3.12.3, GTK 3 (PyGObject), PC portable Acer Nitro AN515-58.
- MSFS 2020 via Steam/Proton ; disque NTFS monté en `/mnt/GamesStor` (ntfs-3g, type `fuseblk`), vu comme `E:` sous Windows (double démarrage).
- Community : `/mnt/GamesStor/Microsoft Flight Simulator/Packages/Community`.
- Stock : `/mnt/GamesStor/MSFS_Addons_Stock` (même partition obligatoire).
- ~175 mods (livrées A320, PMDG, FlyByWire, scenery, outils).

## 4. Découvertes techniques (ne pas les réapprendre)

1. **Les liens symboliques créés par ntfs-3g sont de type Interix** : fichiers de 98 octets, attribut système, que Windows et le Linker ignorent (affichés rouges, absents du panneau Community). Ils fonctionnent pour MSFS sous Linux mais pas sous Windows.
2. **Solution : créer de vraies jonctions Windows depuis Linux.** On crée un dossier vide (`os.mkdir`) puis `os.setxattr(chemin, "system.ntfs_reparse_data", donnees, follow_symlinks=False)`. Format identique à `mklink /J` et au Linker (vérifié avec `fsutil reparsepoint query`) : tag `0xA0000003`, `struct.pack("<IHH", tag, len(corps), 0)` + `struct.pack("<HHHH", 0, len(substitut), len(substitut)+2, len(affiche))` + nom substitut UTF-16-LE `\??\E:\chemin\` (avec backslash final) + `00 00` + nom affiché `E:\chemin` + `00 00`. La lettre du disque est un réglage (`lettre_windows`, défaut `E:`).
3. Sous Linux, ces jonctions apparaissent comme des liens symboliques vers `/mnt/GamesStor/...` (chemin absolu avec `/` final), lisibles et supprimables avec `os.unlink` ou `rm` (le mod cible n'est pas touché). Lire `system.ntfs_reparse_data` avec `os.getxattr` donne une erreur E/S (sans importance).
4. **Cache FUSE d'environ 1 s** : juste après sa création, une jonction est vue comme un dossier vide ordinaire. `liens.py` attend la reconnaissance (`_attendre_lien`) et ne déplace jamais un dossier déjà présent dans le stock. Ne jamais utiliser `shutil.rmtree` sur un lien ou une jonction.
5. **Casse** : le dossier est `SimObjects/AirPlanes` (P majuscule) chez certains mods ; toujours chercher sans tenir compte de la casse.
6. **`content_type` du manifest est peu fiable** (livrées marquées AIRCRAFT, types fantaisistes, vides). La catégorie de départ combine le type, la présence de `flight_model.cfg` (avion) ou non (livrée), `html_ui`, etc.
7. **Miniatures** : `ContentInfo/<sous-dossier>/Thumbnail.jpg` (casse variable), ou pour les livrées `SimObjects/.../texture.xxx/thumbnail_small.JPG`. Recherche limitée à 6 niveaux et 400 dossiers par mod.
8. **PMDG** : les paquets `pmdg-aircraft-*-liveries` contiennent les livrées officielles (noms contenant `_or_`) et des livrées tierces (flightsim.to) dans `SimObjects/Airplanes`. Les livrées tierces peuvent être liées une par une (jonction dans le dossier PMDG, cible dans `STOCK/_<paquet>/<livrée>`) : MSFS les accepte. Leur clé interne est le chemin relatif (`pmdg-aircraft-77f-liveries/SimObjects/Airplanes/<livrée>`).
9. **Linker de bad2000** (Windows) : ses « dossiers personnalisés » sont de vrais sous-dossiers de la bibliothèque, d'où le stock rangé par catégories. Il reconnaît les jonctions (même créées depuis Linux) et ignore les liens Interix. Il affiche `_pmdg-...` comme un dossier. Un utilisateur a signalé que « Launch Simulator » peut nettoyer Community : ne pas le tester sur le vrai Community. Réglages du Linker : `C:\ProgramData\msfs addons linker`.
10. Les paquets gérés par des installateurs externes (PMDG Operations Center, FlyByWire) peuvent remplacer un lien par un vrai dossier à la mise à jour : protégés par défaut.

## 5. Architecture (dossier du projet)

- `gui.py` : fenêtre GTK 3 (onglets Mods et Paramètres), filtres à choix multiples (`SelecteurMultiple`), zoom des images (double-clic ou survol), clic droit pour verrouiller/déverrouiller, bouton de déplacement vers le stock.
- `moteur.py` : lecture de Community et du stock, catégories automatiques, états (`actif (réel)`, `actif (lien)`, `inactif`), livrées internes PMDG, `chemins(nom)`.
- `liens.py` : `creer_jonction`, `activer`, `desactiver`, `ranger_en_stock(nom, categorie)`, `changer_categorie`, `recreer_lien`, `destination_stock`.
- `config.py` : réglages dans `~/.config/addon-linker/config.json` (`community`, `stock`, `lettre_windows`, `zoom_mode`, `zoom_delai`, `ignorer_protection`) et `categories.json` (catégories choisies à la main pour les mods pas encore déplacés).
- `protection.py` : `proteges.json` (`manuel`, `debloques`) et préfixes automatiques `pmdg-aircraft-`, `flybywire-aircraft-`, `flybywire-externaltools-`.
- `miniatures.py` : recherche des images.
- Scripts de diagnostic (peuvent être supprimés) : `scan_mods.py`, `scan_etranges.py`, `test_jonction.py`.
- `extras/` : lanceur `.desktop` (modèle) et icône SVG.

Organisation du stock : `STOCK/<Catégorie>/<mod>` ; livrées internes PMDG : `STOCK/_<paquet>/<livrée>`. Changer la catégorie d'un mod déplacé déplace son dossier et recrée sa jonction.

## 6. État (fonctionnel et testé dans MSFS 2020 sous Proton, Windows et avec le Linker)

Lecture et classement de tous les mods, miniatures et zoom, filtres, activation et désactivation, déplacement vers le stock, catégories modifiables, livrées PMDG internes, protection des mods non déplaçables avec dérogation, jonctions compatibles Windows et Linker, lanceur et icône.

À ce jour, seuls une dizaine de mods (livrées Air Austral et deux livrées PMDG) ont été déplacés dans le stock ; les autres sont encore des vrais dossiers dans Community.

## 7. Reste à faire

1. Déplacer le reste des mods par lots (en commençant par les livrées, en vérifiant dans MSFS), puis vérifier le résultat côté Windows avec le Linker.
2. **Carte du monde pour les scenery** : les manifests n'ont pas de coordonnées ; idée : deviner le code ICAO dans le nom ou titre du mod et le situer avec la base publique OurAirports (`airports.csv`), sur une carte du monde dessinée dans GTK.
3. Nettoyage : `/mnt/GamesStor/TestCommunity`, `/mnt/GamesStor/test_lien`, scripts de test.
4. MSFS 2024 : second dossier Community, profils.
5. Icône à revoir ; option pour limiter la recherche au titre ; dossier `_pmdg-...` visible dans le Linker de bad2000.

## 8. Reprendre dans une nouvelle conversation

Joindre ou donner l'adresse de ce dépôt, demander de lire `CONTEXT.md`, puis indiquer la tâche (par exemple « on attaque la carte du monde, étape par étape »). Pour modifier un fichier, demander à Claude de lire d'abord la version du dépôt (lien « Raw » GitHub) plutôt que de la reconstruire de mémoire.
