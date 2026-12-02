# Revue du 02/12/2026 : mockup-review-showcase (FINI)

- Branche : https://github.com/anthohunt/mockup-review-showcase/tree/revue-0212 (jamais fusionnée dans `main`)
- Run CI vert (10 tests, liens externes compris) : https://github.com/anthohunt/mockup-review-showcase/actions/runs/46907939537
- Audit complet : [docs/audit-0212.md](audit-0212.md) (24 critiques : 6 hautes, 11 moyennes, 7 basses)

## Ce qui a été fait sur `revue-0212`

1. Ajout des vrais enregistrements d'écran (`docs/demo.gif`, `docs/demo.fr.gif`) et du schéma d'architecture, repris de `refonte` **en fichiers seulement** : l'historique de `refonte`, qui contient les anciens liens Google Drive, n'est pas embarqué.
2. Libellés du schéma alignés sur le texte : « mockup » partout, et « Password service » / « Contrôle d'accès » au lieu de « Password door » / « Porte ».
3. README anglais et français réécrits. L'ordre devient : titre, accroche, enregistrement, puis Pourquoi, Ce que fait le client, Architecture, État et limites, Auteur. L'interface décrite est celle qu'on voit à l'écran (onglets de version, statuts, validation). Les chiffres sont datés, les limites et le rôle de l'auteur sont indiqués. Les liens vers la fiche sont canoniques.
4. `LICENSE` « tous droits réservés ».
5. `tests/test_showcase.py` (bibliothèque standard Python), qui vérifie :
   - les liens et images locaux, et les textes alternatifs ;
   - la parité EN/FR : sections, puces et chiffres ;
   - la validité des SVG et des GIF, et la taille des GIF ;
   - l'absence d'e-mails, d'IP, de chemins locaux, de liens Drive, de clés et du nom de l'employeur ;
   - les liens externes, en CI.
6. `.github/workflows/checks.yml` : les tests tournent à chaque push.

## Critiques de l'audit

| # | Critique | État |
|---|---|---|
| C1 | Ni image ni démo dans le README | **Fait** : vrai GIF en tête, schéma, lien vers la fiche |
| C2 | `main` périmée, `refonte` jamais fusionnée | **À valider par Anthony** : fusionner `revue-0212` dans `main` (voir gestes) |
| C3 | Le README décrit une interface différente des captures | **Fait** |
| C4 | `.claude/settings.json` publié (`bypassPermissions`, identité git) | **À valider par Anthony** : le fichier est sur `revue-0212` (commit b655c2f, configuration de la session). Je l'ai laissé pour ne pas casser la session. Il ne doit pas arriver sur `main` : fusionner en *squash* et retirer ce fichier du commit de fusion. |
| C5 | Liens Drive (qui exposent l'e-mail personnel) dans l'historique de `refonte` | **À valider par Anthony** : couper le partage public des deux fichiers Drive, puis supprimer la branche `refonte`. `revue-0212` ne contient pas ces commits. |
| C6 | Aucun chiffre | **Fait** : « 10 projets, 43 versions archivées au 17/11/2026 », chiffres repris de `refonte`. **À valider par Anthony** : les mettre à jour à la date de fusion. |
| C7 | Pas de licence | **Fait** : « tous droits réservés ». **À valider par Anthony** : ce choix, ou CC BY 4.0 pour le texte et les images. |
| C8 | La fiche du site indique « Live: No » alors que le README dit « en service » | **Non fait** : c'est la production du site (voir gestes) |
| C9 | L'og:image de la fiche est celle du projet « boucle » | **Non fait** : production du site (voir gestes) |
| C10 | La fiche n'a aucune image | **Non fait** : production du site (voir gestes) |
| C11 | Quatre noms différents pour le projet | **Fait dans le dépôt** : « Mockup review room » / « Salle de revue des maquettes », comme le `<title>` du site. Tuile de l'accueil : voir gestes. |
| C12 | Ni architecture, ni rôle de l'auteur, ni limites | **Fait** |
| C13 | Ni code, ni CI | **CI faite** (lien ci-dessus). Extrait de code anonymisé : **non fait**, car le code est privé et sa publication relève d'Anthony. |
| C14 | Anglais calqué du français | **Fait** : « password service », « short-lived access token », etc. |
| C15 | README français mêlé d'anglais (« mails », « user stories ») | **Fait** : « e-mail », « récit utilisateur (*user story*) », « hachés et salés ». |
| C16 | Texte alternatif « clic : vidéo complète » sans lien | **Fait** : mention retirée |
| C17 | Messages de commit mêlant les deux langues | **Fait** pour les nouveaux commits, tous en anglais. Historique existant : **non fait**, l'historique n'est pas réécrit. Un *squash merge* donnera un seul commit propre sur `main`. |
| C18 | Bandeau auteur placé avant le titre | **Fait** |
| C19 | Ni tag ni release | **À valider par Anthony** : release `v1.0` après la fusion |
| C20 | Topics trop génériques | **À valider par Anthony** : voir réglages proposés |
| C21 | Branches de travail visibles | **À valider par Anthony** : supprimer `refonte` et `revue-0212` après la fusion |
| C22 | Deux GIF de 1,27 Mo dans git | **Non fait** : ce sont de vrais enregistrements et les recompresser dégraderait les sous-titres. Le test borne leur taille à 2 Mo. Option : déposer un MP4 en pièce jointe GitHub. |
| C23 | Lien vers la fiche non canonique | **Fait** : `/en/?p=revue-maquettes` en anglais, `/?p=revue-maquettes` en français |
| C24 | Aucun moyen de contacter l'auteur | **Fait** : lien vers le site, où figurent les coordonnées. Aucun e-mail dans le dépôt. |

## Réglages GitHub proposés (non appliqués)

- **Description :** `Review room for clickable app mockups: one link per project, comments pinned to screen elements, every version kept, AI agents publish with short-lived tokens. Description and demo; the code is private.`
- **Site (homepage) :** `https://ingevision.cloud/en/?p=revue-maquettes`
- **Topics :** `design-review`, `mockup`, `feedback`, `annotation`, `playwright`, `nginx`, `docker`, `python`, `ai-agents`, `showcase` (retirer `web-app`)

## Gestes à valider (dans l'ordre)

1. **Fusion.** Fusionner `revue-0212` dans `main` en *squash*, sans `.claude/settings.json` :
   ```
   git checkout main
   git merge --squash revue-0212
   git rm --cached .claude/settings.json
   git commit
   ```
   Vérifier ensuite que le workflow `checks` est vert sur `main`.
2. **Google Drive.** Retirer le partage public des deux vidéos de la revue dont les liens figurent dans les commits 71587ee et 2de9713. Puis supprimer les branches `refonte` et `revue-0212`.
3. **Réglages GitHub.** Appliquer la description, le site et les topics ci-dessus. Puis créer la release `v1.0`.
4. **Fiche ingevision.cloud, page `revue-maquettes`** :
   - « Live / En ligne » : mettre « Oui (privé, sur mot de passe) » au lieu de « Non » ;
   - og:image et twitter:image : `https://ingevision.cloud/img/revue-maquettes.webp` au lieu du poster de « boucle » ;
   - ajouter la capture `img/revue-maquettes.webp` à la fiche, avec un texte alternatif ;
   - aligner le titre de la tuile de l'accueil (« La maquette… ») sur « Salle de revue des maquettes ».
5. **Après la fusion.** Si la fiche recopie le README de `main`, vérifier que les images en chemin relatif (`docs/demo.gif`, `docs/architecture.svg`) s'y affichent. Sinon, les servir depuis `raw.githubusercontent.com` ou depuis `/img/`.
6. **Lien LinkedIn.** Il n'a pas pu être testé depuis ce conteneur (proxy). Le vérifier à la main.
