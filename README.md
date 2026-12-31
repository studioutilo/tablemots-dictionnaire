# Dictionnaire de TableMots

Liste de mots français utilisée par l'app TableMots, publiée ici sous sa forme modifiable, comme le demande la licence MPL 2.0.

- `web/mots.txt` : environ 399 000 mots (de 2 à 15 lettres, sauf quatre plus longs), formes fléchies comprises, en majuscules et sans accents.
- `web/accents.txt` : l'écriture accentuée de ces mots.
- `outils/convertir_mots.py` : convertit `mots.txt` en liste lisible, un mot par ligne, et inversement.
- `outils/preparer_accents.py` : refait `accents.txt` à partir des sources.

L'app applique ensuite quelques corrections dans son propre code (mots de deux lettres, abréviations, mots ajoutés ou écartés). Ce code ne fait pas partie de ce dépôt.

## Origine et licences

La liste dérive du dictionnaire orthographique [Grammalecte](https://grammalecte.net/) 7.5, par Olivier R. et ses contributeurs (paquet npm [dictionary-fr](https://www.npmjs.com/package/dictionary-fr) 3.0.0). Modifications : formes fléchies dépliées, accents retirés, mots ajoutés.

- Les fichiers de ce dépôt sont soumis à la Mozilla Public License 2.0 : [texte complet](web/LICENCE-MPL-2.0.txt), aussi sur https://mozilla.org/MPL/2.0/.
- Environ 85 mots et des écritures accentuées viennent du [Wiktionnaire](https://fr.wiktionary.org/), par le paquet npm [@langle/fr](https://www.npmjs.com/package/@langle/fr) (données extraites par wiktextract, publiées par kaikki.org). Ils sont sous licence CC BY-SA 4.0, au nom des contributeurs du Wiktionnaire : [texte complet](web/LICENCE-CC-BY-SA-4.0.txt).

Auteurs et détail des modifications : [LICENCE-dictionnaire.txt](web/LICENCE-dictionnaire.txt).

Ce n'est pas un dictionnaire officiel de compétition. Ce projet est indépendant : il n'est lié ni à Grammalecte, ni au Wiktionnaire, ni à un éditeur de jeux, ni à une fédération.
