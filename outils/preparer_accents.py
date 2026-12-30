#!/usr/bin/env python3
"""Fabrique web/accents.txt : l'écriture réelle (accents, œ, æ) des mots de web/mots.txt.

mots.txt est en majuscules sans accents, alors que les pages du Wiktionnaire s'appellent « goûtu » ou « œuf ».
accents.txt donne donc, pour chaque mot qui a au moins une écriture accentuée, toutes ses écritures
(COTE : cote, coté, côte, côté). Un mot absent du fichier s'écrit simplement en minuscules.
À relancer seulement quand mots.txt change :

    npm pack dictionary-fr@3.0.0 @langle/fr@2026.1214.0     (puis décompresser chaque archive dans son dossier)
    python3 outils/preparer_accents.py <dossier de dictionary-fr> <dossier de @langle/fr>

Sources : Grammalecte 7.5 (MPL 2.0) ; Wiktionnaire via @langle/fr (CC BY-SA 4.0) pour les mots que Grammalecte n'a pas.
Format : une écriture par ligne, triées par mot sans accents ; premier caractère = chr(48 + longueur du début
commun avec la ligne précédente), comme dans mots.txt.
"""
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

WEB = Path(__file__).resolve().parent.parent / "web"

# Mots ajoutés à la main, absents des deux sources : (début sans accents, début réel).
A_LA_MAIN = [("GOUTU", "goûtu"), ("TOLAMES", "tôlâmes"), ("TOLATES", "tôlâtes"), ("TOLAT", "tôlât"), ("TOL", "tôl"),
             ("KEA", "kéa"), ("VEDA", "véda")]


def norme(mot):
    mot = mot.replace("œ", "oe").replace("æ", "ae")
    return "".join(c for c in unicodedata.normalize("NFD", mot) if not unicodedata.combining(c)).upper()


def lire_mots():
    mots, precedent = [], ""
    for ligne in (WEB / "mots.txt").read_text(encoding="utf-8").split("\n"):
        if ligne:
            precedent = precedent[: ord(ligne[0]) - 48] + ligne[1:]
            mots.append(precedent)
    return mots


def formes_grammalecte(dossier):
    """Déplie les suffixes du dictionnaire Hunspell (drapeaux de deux caractères)."""
    drapeaux = lambda s: [s[i:i + 2] for i in range(0, len(s), 2)]
    regles = defaultdict(list)
    for ligne in (dossier / "index.aff").read_text(encoding="utf-8").split("\n"):
        t = ligne.split()
        if len(t) > 4 and t[0] == "SFX":
            ajout, _, suite = t[3].partition("/")
            regles[t[1]].append(("" if t[2] == "0" else t[2], "" if ajout == "0" else ajout,
                                 drapeaux(suite), re.compile(f"(?:{t[4]})$")))

    def deplier(mot, drap, niveau=0):
        yield mot, drap
        if niveau > 2:
            return
        for d in drap:
            for retrait, ajout, suite, condition in regles.get(d, ()):
                if mot.endswith(retrait) and condition.search(mot):
                    yield from deplier(mot[: len(mot) - len(retrait)] + ajout, suite, niveau + 1)

    for ligne in (dossier / "index.dic").read_text(encoding="utf-8").split("\n")[1:]:
        mot, _, drap = ligne.split("\t")[0].split(" ")[0].partition("/")
        for forme, d in deplier(mot, drapeaux(drap)) if mot else ():
            if "()" not in d and forme == forme.lower():  # () = forme intermédiaire ; majuscule = nom propre
                yield forme


def formes_wiktionnaire(dossier):
    formes = set(json.loads((dossier / "vocab.json").read_text(encoding="utf-8")))
    for f in sorted((dossier / "lemmas").glob("dict-*.json")):
        for forme, bases in json.loads(f.read_text(encoding="utf-8")).items():
            formes.update([forme], bases if isinstance(bases, list) else [bases])
    return (f for f in formes if f == f.lower() and f.isalpha())


def main(grammalecte, langle):
    mots = lire_mots()
    connus = set(mots)
    ecritures = defaultdict(set)
    for forme in formes_grammalecte(grammalecte):
        if norme(forme) in connus:
            ecritures[norme(forme)].add(forme)
    manquants = connus - ecritures.keys()
    for forme in formes_wiktionnaire(langle):
        if norme(forme) in manquants:
            ecritures[norme(forme)].add(forme)
    for mot in connus - ecritures.keys():
        for debut, reel in A_LA_MAIN:
            if mot.startswith(debut):
                ecritures[mot].add(reel + mot[len(debut):].lower())
                break
    lignes, precedent, n = [], "", 0
    for mot in mots:
        formes = sorted(ecritures.get(mot, ()))
        if all(f.upper() == mot for f in formes):
            continue
        n += 1
        for f in formes:
            i = 0
            while i < min(len(f), len(precedent)) and f[i] == precedent[i]:
                i += 1
            lignes.append(chr(48 + i) + f[i:])
            precedent = f
    (WEB / "accents.txt").write_text("\n".join(lignes), encoding="utf-8")
    print(f"{n} mots accentués, {len(lignes)} écritures, "
          f"{len(connus - ecritures.keys())} mots sans source (écrits en minuscules)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(Path(sys.argv[1]), Path(sys.argv[2]))
