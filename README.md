# Plan évaluation et financé

Outil de gestion du risque pour le trading de futures, en **un seul fichier HTML** (aucune dépendance, aucun serveur). Il est pensé pour être utilisé sur téléphone pendant la séance.

**Version actuelle : v15** (29/11/2026). Le numéro de version est affiché en bas de l'outil.

## Ce que fait l'outil

- Affiche un feu **GO / pas GO** avant chaque trade.
- Calcule le **risque à prendre** sur le prochain trade, la perte max et le gain probable. L'écran est volontairement épuré : le montant du prochain trade doit se lire d'un coup d'œil.
- Gère deux types de compte, chacun avec une phase **Évaluation** et une phase **Financé** :
  - **Signature (statique)**
  - **Rapide EOD 50K**
- Suit le P&L du jour, l'historique des trades (Gagné / Perdu / Annuler), la progression vers l'objectif et le drawdown restant.
- Applique les règles de discipline : trades max par jour, pertes d'affilée max, pause après pertes, plage horaire interdite (heure de Paris).
- Après 2 pertes d'affilée : écran rouge avec le minuteur de la pause (15 min) et la consigne **« VERROUILLE TON COMPTE »** : cliquer sur le verrouillage du compte de trading sur la plateforme, sans réfléchir.
- Réglages modifiables par compte et par phase (drawdown initial, objectif, consistance, risque minimal, pourcentages de risque, etc.).

## Vocabulaire

- **Drawdown** : ce qu'il reste avant de perdre le compte. C'est toujours la grandeur affichée dans la carte de progression.
- **Coussin** : n'existe qu'en **financé**. C'est la part du drawdown au-dessus du drawdown initial. Une fois le coussin à construire atteint, l'excédent est retirable (payout).
- **Évaluation** : pas de coussin, seulement un objectif de profit.

Comportement selon le compte :

| Compte | Drawdown | Exemple |
|--------|----------|---------|
| **Signature** (statique) | Drawdown initial + gains cumulés | 500 $ au départ, +300 $ → 800 $ le lendemain. Objectif +1 000 $ → drawdown de 1 500 $ ; affichage `800 $ / 1 500 $` |
| **Rapide EOD 50K** (suiveur fin de journée) | Revient au drawdown initial à chaque clôture, jusqu'au verrouillage du plancher | 2 000 $ au départ, +300 $ en fin de journée → 2 000 $ le lendemain ; l'objectif de profit est rappelé sous le montant |

## Pré-réglages et règle de risque

Le gros montant affiché est le risque du prochain trade : il suit toujours le **drawdown restant**, à ne pas dépasser. Hypothèse de base : gain moyen de **1,8 R** par trade gagné.

| Phase | Risque par trade |
|-------|------------------|
| Signature, évaluation | 20 % du drawdown au départ (100 $), puis 30 % du drawdown restant dès que tu es en gain (240 $ à 800 $). Réglé pour valider vite |
| Rapide, évaluation | objectif du jour ÷ gain moyen, plafonné à 10 % du drawdown restant, minimum 200 $ |
| Financé, Signature | 6 % du drawdown restant, minimum 50 $ |
| Financé, Rapide | 5 % du drawdown restant, minimum 200 $ |

**Aucune limite de trades par jour par défaut.** Le réglage « Trades max par jour » reste disponible : 0 = illimité, ou un nombre pour poser un plafond.

En financé, le pourcentage est **le même avant et après** le coussin : plus de chute brutale du risque à la cible.

Simulations (1,8 R, 6 trades max par jour comme hypothèse de calcul ; en évaluation Signature la limite ne change pas les probabilités, trades indépendants, taux de réussite fixe, sans autres règles du prop firm) :

| | 45 % de gagnants | 50 % de gagnants |
|---|---|---|
| Signature éval : compte validé · jours moyens | 79 % · 4,6 j (v10 : 74 % · 3,7 j) | 92 % · 3,8 j (v10 : 89 % · 3,3 j) |
| Rapide éval : compte validé | 85 % (v10 : 82 %) | 96 % (v10 : 95 %) |
| Signature financé : compte perdu en 120 jours | 6 % (v10 : 16 %) | 1 % |
| Rapide financé : compte perdu en 120 jours | 15 % (v10 : 17 %) | 4 % |

Ces chiffres donnent un ordre de grandeur, pas une garantie : sous environ 40 % de gagnants, aucun réglage ne protège le compte.

## Utilisation

1. Ouvrir la page (voir la section Déploiement).
2. Choisir le compte et la phase (Évaluation / Financé).
3. Avant chaque trade : valider le setup (« Setup complet et valide ») puis prendre le risque affiché.
4. Après le trade : appuyer sur **Gagné** ou **Perdu**.
5. En fin de journée : **Clôturer la journée**.

Le thème est **sombre par défaut**. Les boutons « Thème » et « Plein écran » sont tout en bas de la page, au-dessus du numéro de version. Le choix du thème n'est pas mémorisé.

Deux champs discrets, **sans libellé**, sont placés sous « Perte max » et « Gain probable » : saisir le **risque réellement pris** (à gauche) et/ou le **gain réellement encaissé** (à droite) avant d'appuyer sur Perdu / Gagné. Laissés vides, l'outil utilise ses valeurs calculées. Ils se vident après chaque trade.

Le P&L du jour peut aussi être corrigé dans la carte « Progression » (« Corriger le P&L du jour »).

## Fichiers du dépôt

| Fichier | Rôle |
|---------|------|
| `index.html` | L'outil (ancien `Gestion_risque_plan_…_vN.html`, renommé) |
| `apple-touch-icon.png` | Icône de l'écran d'accueil iPhone (180×180) |
| `icon-192.png`, `icon-512.png` | Icônes Android / installation |
| `manifest.webmanifest` | Nom et icônes de l'application installée |

Tous ces fichiers doivent être **dans le même dossier**, à la racine du dépôt (ou du dossier publié).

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
   var VERSION='v15',BUILD='29/11/2026';
   ```

2. Ajouter une ligne au journal des versions ci-dessous.
3. Commit et push.

Pour savoir quelle version est chargée sur le téléphone, regarder le bas de la page. Si l'ancienne version s'affiche encore après un déploiement, recharger la page sans cache (ou fermer et rouvrir l'icône de l'écran d'accueil).

## Plein écran sur téléphone

- **Android (Chrome)** : bouton « Plein écran » en haut de l'outil.
- **iPhone (Safari)** : Apple n'autorise pas le plein écran pour une page web. L'icône de l'écran d'accueil est celle de `apple-touch-icon.png` ; si l'ancien carré gris reste affiché, supprimer l'icône et la recréer. Ouvrir la page, appuyer sur Partager → **« Sur l'écran d'accueil »**, puis lancer l'outil depuis l'icône créée : il s'affiche sans barre Safari.

## Données et sauvegarde

Les réglages et l'état (P&L, historique, comptes) sont enregistrés dans le **`localStorage` du navigateur**, uniquement sur l'appareil utilisé.

- Rien n'est envoyé sur un serveur et rien n'est stocké dans le dépôt.
- Les données sont liées à l'adresse de la page : changer de domaine ou de dépôt repart de zéro.
- Vider les données du navigateur ou du site efface l'état de l'outil.
- Une icône d'écran d'accueil sur iPhone peut avoir son propre stockage, séparé de Safari.

## Journal des versions

| Version | Date | Changements |
|---------|------|-------------|
| v15 | 29/11/2026 | Plus de limite de trades par jour sur tous les comptes ; le réglage reste disponible (0 = illimité) |
| v14 | 29/11/2026 | Pause après pertes : message très visible qui demande de verrouiller le compte de trading sur la plateforme pendant la durée de la pause, avec le minuteur en gros |
| v13 | 29/11/2026 | Plus de limite de trades par jour en Signature évaluation ; le réglage « Trades max par jour » accepte 0 (= illimité) |
| v12 | 29/11/2026 | Signature évaluation plus rapide : risque de départ 100 $ (20 % du drawdown), puis 30 % du drawdown restant en gain |
| v11 | 29/11/2026 | Pré-réglages optimisés par simulation (gain moyen 1,8 R, même risque avant et après le coussin, risque d'évaluation Signature réduit) ; nouveaux réglages « risque au départ » et « risque en gain » ; les anciens réglages enregistrés sont mis à jour une fois, sans toucher au P&L |
| v10 | 28/11/2026 | Vocabulaire clarifié : drawdown ≠ coussin ; la progression affiche le drawdown (`800 $ / 1 500 $` en statique) ; réglages renommés |
| v9 | 28/11/2026 | Icône d'écran d'accueil (icône fournie par Malik, jauge avec un R) et manifest pour l'installation |
| v8 | 28/11/2026 | Retour des champs « risque réel » et « gain réel », au minimum de texte : deux champs sans libellé sous « Perte max » et « Gain probable » |
| v7 | 28/11/2026 | Écran épuré : retrait des lignes d'infos secondaires sous le montant du prochain trade, des champs « risque réel » et « gain réel », et du titre en haut ; thème et plein écran déplacés en bas |
| v6 | 28/11/2026 | Numéro de version affiché dans l'outil ; bouton plein écran ; thème sombre par défaut ; README |
| v5 | — | Version précédente |
