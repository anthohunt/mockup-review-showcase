[English](README.md) · **Français**

# Salle de revue des maquettes

**Un client relit la maquette cliquable de sa future appli, et chaque remarque devient un fil numéroté, épinglé sur l'élément d'écran qu'elle concerne.**

![Un client commente un bouton, valide une correction, passe en vue téléphone puis ouvre le suivi des retours](docs/demo.fr.gif)

*Enregistrement d'écran de l'outil réel, sur un projet de démonstration aux données inventées (« Biblio Quartier »). [Sous-titres en anglais](docs/demo.gif).*

Fiche du projet : [ingevision.cloud](https://ingevision.cloud/?p=revue-maquettes) · Le code, les maquettes et leurs commentaires sont privés ; ce dépôt décrit le projet.

## Pourquoi

Une maquette envoyée en fichier se perd dans les e-mails : on ne sait plus quelle version le client a vue, les retours arrivent en paragraphe vague, et chaque projet réinvente sa page de relecture. Les agents IA qui construisent les maquettes doivent aussi pouvoir publier sans détenir aucun mot de passe.

## Ce que fait le client

- **Un lien par projet.** Le client saisit le mot de passe du projet, puis son nom et son adresse e-mail. Aucun compte à créer.
- **Tout se commente.** En mode Commenter, un clic sur un élément, une section ou un récit utilisateur (*user story*), ou une phrase sélectionnée. Chaque remarque est soit une demande de changement, soit une question, avec des captures au besoin.
- **Suivre l'état.** Chaque fil a un numéro et un statut. Un fil corrigé attend que le client le valide ; un clic sur un fil ouvre son écran et encadre l'élément.
- **Comparer les versions.** Un onglet par version ; les anciennes restent en ligne avec leurs fils. Un interrupteur affiche la maquette dans un cadre de téléphone de 390 pixels.
- **Garder ou non les propositions.** Ce que l'IA ajoute sans qu'on le lui demande est construit désactivé ; le client l'essaie, puis le garde ou non.
- **Dire « Commentaires terminés ».** Un bouton m'envoie un e-mail quand le client a fini.

## Architecture

![Architecture : le client ouvre le hub nginx, qui vérifie le mot de passe du projet auprès du contrôle d'accès et sert les maquettes et le gabarit commun ; les fils vont au service de commentaires, qui prévient le propriétaire par e-mail ; l'agent IA de maquette publie chaque version sur le hub et l'étiquette dans un dépôt git privé](docs/architecture.fr.svg)

- **Hébergement.** Un seul VPS personnel, Docker derrière Traefik : un hub nginx, un contrôle d'accès et un service de commentaires (tous deux en Python).
- **Accès.** Un mot de passe par projet et un pour le propriétaire, conservés hachés et salés. Les agents IA reçoivent un jeton d'accès de courte durée (15 minutes par défaut), valable pour un seul projet et jamais enregistré.
- **Gabarit commun.** Toutes les maquettes chargent le même gabarit versionné. Un vérificateur en lecture seule (Node.js, Playwright) ouvre la maquette publiée comme un client et la refuse au moindre écart : mauvaise adresse, gabarit périmé, version non datée, tutoriel absent, erreur JavaScript, défilement horizontal sur un écran de 390 pixels.
- **Historique des versions.** Chaque version publiée est étiquetée dans un dépôt git privé : une ancienne maquette se rouvre toujours.

## État et limites

- **En service depuis le 8 novembre 2026 :** 10 projets et 43 versions archivées au 17 novembre 2026.
- **Pas de démo publique.** Chaque projet est derrière son mot de passe ; l'enregistrement ci-dessus en est la seule vue publique.
- **Un seul serveur.** Pas de redondance ; l'archive git des versions sert de sauvegarde.
- **Code non publié.** Ce dépôt ne contient que la description, les enregistrements et le schéma. Sa CI vérifie que les liens, les images et les versions anglaise et française du README restent cohérents.

## Auteur

Conçu, construit et exploité par **Anthony Hunt**, ingénieur IA à Albi : conception du produit, gabarit, services, déploiement et chaîne d'agents.
[ingevision.cloud](https://ingevision.cloud/) (coordonnées sur le site) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

Textes, enregistrements et schéma © Anthony Hunt, tous droits réservés (voir [LICENSE](LICENSE)).
