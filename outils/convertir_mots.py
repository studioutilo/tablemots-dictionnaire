#!/usr/bin/env python3
"""Convertit web/mots.txt en liste lisible (un mot par ligne), et inversement.

    python3 outils/convertir_mots.py lire mots-lisibles.txt      (web/mots.txt vers une liste lisible)
    python3 outils/convertir_mots.py ecrire mots-lisibles.txt    (liste lisible vers web/mots.txt)

Format de mots.txt : mots triés, un par ligne ; premier caractère = chr(48 + longueur du début commun avec
le mot précédent), puis le reste du mot.
"""
import sys
from pathlib import Path

MOTS = Path(__file__).resolve().parent.parent / "web" / "mots.txt"


def lire(texte):
    mots, precedent = [], ""
    for ligne in texte.split("\n"):
        if ligne:
            precedent = precedent[: ord(ligne[0]) - 48] + ligne[1:]
            mots.append(precedent)
    return mots


def ecrire(mots):
    lignes, precedent = [], ""
    for mot in sorted(set(mots)):
        i = 0
        while i < min(len(mot), len(precedent)) and mot[i] == precedent[i]:
            i += 1
        lignes.append(chr(48 + i) + mot[i:])
        precedent = mot
    return "\n".join(lignes) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("lire", "ecrire"):
        raise SystemExit(__doc__)
    fichier = Path(sys.argv[2])
    if sys.argv[1] == "lire":
        fichier.write_text("\n".join(lire(MOTS.read_text(encoding="utf-8"))) + "\n", encoding="utf-8")
    else:
        MOTS.write_text(ecrire(fichier.read_text(encoding="utf-8").split()), encoding="utf-8")
