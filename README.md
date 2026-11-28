# Plan évaluation et financé

Outil de gestion du risque pour le trading de futures, en **un seul fichier HTML** (aucune dépendance, aucun serveur). Il est pensé pour être utilisé sur téléphone pendant la séance.

**Version actuelle : v8** (28/11/2026). Le numéro de version est affiché en bas de l'outil.

## Ce que fait l'outil

- Affiche un feu **GO / pas GO** avant chaque trade.
- Calcule le **risque à prendre** sur le prochain trade, la perte max et le gain probable. L'écran est volontairement épuré : le montant du prochain trade doit se lire d'un coup d'œil.
- Gère deux types de compte, chacun avec une phase **Évaluation** et une phase **Financé** :
  - **Signature (statique)**
  - **Rapide EOD 50K**
- Suit le P&L du jour, l'historique des trades (Gagné / Perdu / Annuler), la progression vers l'objectif et le plancher de drawdown.
- Applique les règles de discipline : trades max par jour, pertes d'affilée max, pause après pertes, plage horaire interdite (heure de Paris).
- Réglages modifiables par compte et par phase (buffer, objectif, consistance, risque minimal, etc.).

## Utilisation

1. Ouvrir la page (voir la section Déploiement).
2. Choisir le compte et la phase (Évaluation / Financé).
3. Avant chaque trade : valider le setup (« Setup complet et valide ») puis prendre le risque affiché.
4. Après le trade : appuyer sur **Gagné** ou **Perdu**.
5. En fin de journée : **Clôturer la journée**.

Le thème est **sombre par défaut**. Les boutons « Thème » et « Plein écran » sont tout en bas de la page, au-dessus du numéro de version. Le choix du thème n'est pas mémorisé.

Deux champs discrets, **sans libellé**, sont placés sous « Perte max » et « Gain probable » : saisir le **risque réellement pris** (à gauche) et/ou le **gain réellement encaissé** (à droite) avant d'appuyer sur Perdu / Gagné. Laissés vides, l'outil utilise ses valeurs calculées. Ils se vident après chaque trade.

Le P&L du jour peut aussi être corrigé dans la carte « Progression » (« Corriger le P&L du jour »).

## Déploiement sur GitHub Pages

L'outil se déploie tel quel, sans étape de build.

1. Nommer le fichier **`index.html`** à la racine du dépôt (ou du dossier publié). Cela donne une URL propre, sans accents ni espaces.
2. Dépôt GitHub → **Settings → Pages** → *Build and deployment* → source **Deploy from a branch**, branche `main`, dossier `/ (root)`.
3. Chaque `git push` sur `main` redéploie la page (comptez une à deux minutes).
4. La page est accessible à l'adresse `https://<utilisateur>.github.io/<dépôt>/`.

## Mettre à jour la version

À chaque modification, avant de faire le commit :

1. Dans le script, modifier la ligne :

   ```js
   var VERSION='v8',BUILD='28/11/2026';
   ```

2. Ajouter une ligne au journal des versions ci-dessous.
3. Commit et push.

Pour savoir quelle version est chargée sur le téléphone, regarder le bas de la page. Si l'ancienne version s'affiche encore après un déploiement, recharger la page sans cache (ou fermer et rouvrir l'icône de l'écran d'accueil).

## Plein écran sur téléphone

- **Android (Chrome)** : bouton « Plein écran » en haut de l'outil.
- **iPhone (Safari)** : Apple n'autorise pas le plein écran pour une page web. Ouvrir la page, appuyer sur Partager → **« Sur l'écran d'accueil »**, puis lancer l'outil depuis l'icône créée : il s'affiche sans barre Safari.

## Données et sauvegarde

Les réglages et l'état (P&L, historique, comptes) sont enregistrés dans le **`localStorage` du navigateur**, uniquement sur l'appareil utilisé.

- Rien n'est envoyé sur un serveur et rien n'est stocké dans le dépôt.
- Les données sont liées à l'adresse de la page : changer de domaine ou de dépôt repart de zéro.
- Vider les données du navigateur ou du site efface l'état de l'outil.
- Une icône d'écran d'accueil sur iPhone peut avoir son propre stockage, séparé de Safari.

## Journal des versions

| Version | Date | Changements |
|---------|------|-------------|
| v8 | 28/11/2026 | Retour des champs « risque réel » et « gain réel », au minimum de texte : deux champs sans libellé sous « Perte max » et « Gain probable » |
| v7 | 28/11/2026 | Écran épuré : retrait des lignes d'infos secondaires sous le montant du prochain trade, des champs « risque réel » et « gain réel », et du titre en haut ; thème et plein écran déplacés en bas |
| v6 | 28/11/2026 | Numéro de version affiché dans l'outil ; bouton plein écran ; thème sombre par défaut ; README |
| v5 | — | Version précédente |
