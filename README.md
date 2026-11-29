# Tiens le Cap

*Le cap vers le financé et les payouts, la discipline pour y arriver.*

Outil de gestion du risque pour les comptes de prop firm, en phase d'**évaluation** comme en phase **financée**. Il calcule le risque à prendre sur chaque trade, surveille le drawdown et applique tes règles de discipline : fenêtre de l'Open US, pertes d'affilée, nombre de trades et objectif du jour.

Version actuelle : **v22** (29/11/2026)

---

## Installation

L'outil tient dans un seul fichier HTML : `Tiens_le_Cap_v22.html`.

- **Ordinateur** : ouvre le fichier dans ton navigateur.
- **iPhone** : ouvre le fichier dans Safari, puis Partager → « Sur l'écran d'accueil ». L'icône créée lance l'outil en plein écran, sans la barre de Safari.
- **Android** : bouton « Plein écran » en bas de la page, ou « Ajouter à l'écran d'accueil » dans le navigateur.

---

## Utilisation avant chaque séance

L'outil ne garde **jamais** l'état de ton compte d'une séance à l'autre, ni d'un appareil à l'autre. Avant de trader, tu recopies les chiffres affichés par ta prop firm.

1. Ouvre le bloc **Compte** en haut de la page.
2. Choisis le **type de compte** (Signature ou Rapide EOD 50K) et la **phase** (Évaluation ou Financé).
3. Renseigne :
   - **Drawdown restant ($)** : ce que tu peux encore perdre avant de griller le compte.
   - **Gain cumulé depuis l'ouverture ($)** : ton P&L total depuis l'ouverture du compte. Il peut être négatif.
   - **Dont gain du jour ($)** et **Trades déjà faits aujourd'hui** : seulement si tu as déjà tradé aujourd'hui.
   - En **évaluation Rapide** : **Jours déjà tradés** et **Meilleur jour** (hors aujourd'hui), pour la règle de consistance.
   - En **financé** : la case **Coussin déjà atteint une fois**.
4. Vérifie le récapitulatif et les éventuelles alertes ⚠, puis clique sur **Valider ces chiffres**.

Tant que les chiffres ne sont pas validés, le bandeau affiche **SAISIS TON COMPTE** et le GO reste bloqué.

### Exemples

- **Signature (drawdown statique de 500 $)**, après +300 $ : gain cumulé 300, drawdown restant 800 (500 + 300).
- **Rapide (drawdown suiveur de 2 000 $)**, après plusieurs jours clôturés à +1 200 $ au total : gain cumulé 1 200, drawdown restant 2 000, car le drawdown a suivi tes clôtures.

### Changer de compte en cours de séance

Tu changes le type de compte ou la phase, tu ressaisis les chiffres du nouveau compte et tu valides. Toute modification d'un chiffre demande une nouvelle validation.

### Ce que l'outil recalcule

À partir du drawdown restant et du gain cumulé, l'outil calcule :

- le risque du prochain trade et le gain probable ;
- le reste à gagner jusqu'à l'objectif (en évaluation) ;
- la part au-dessus du drawdown initial, le coussin et l'excédent retirable (en financé) ;
- ce qu'il manque avant le verrouillage du drawdown (sur un drawdown suiveur).

### Contrôles de cohérence

Une alerte ⚠ s'affiche quand tes chiffres ne collent pas avec tes réglages. Par exemple :

- sur un drawdown statique, le drawdown restant n'est pas égal au drawdown initial plus le gain cumulé ;
- sur un drawdown suiveur, le drawdown restant dépasse le drawdown initial plus le gain cumulé, ou il est incompatible avec le verrouillage ;
- un gain du jour est saisi alors qu'aucun trade n'a été fait aujourd'hui.

---

## Pendant la séance

1. Saisis le **RR net du setup**.
2. Quand le setup est complet, clique sur **✓ Setup complet et valide**.
3. Après le trade, clique sur **Gagné** ou **Perdu**. Tu peux corriger le risque réel ou le gain réel dans les petits champs « réel ».
4. En fin de journée, clique sur **Clôturer la journée**. Sur un drawdown suiveur, l'outil recalcule alors le drawdown. En financé, il affiche le montant à retirer.

Le bouton **Nouveau compte** remplit les champs pour un compte neuf : drawdown restant = drawdown initial, gain cumulé = 0.

---

## Risque minimal par trade

Le réglage **Risque minimal par trade ($)** est le plus petit risque que l'outil te proposera. Il correspond à **1 micro × ton stop habituel**. Sur le MNQ, 1 point vaut 2 $ (4 ticks de 0,50 $). Avec un stop de 25 points, le risque minimal est donc de 50 $.

- Le risque proposé ne descend jamais sous ce montant, même près de l'objectif d'évaluation ou de l'objectif du jour. Si tu dépasses un peu l'objectif, ce n'est pas grave : la limite de gain du jour réglée sur la plateforme coupe le trade.
- Il ne dépasse jamais le drawdown restant. Si le drawdown restant est inférieur au risque minimal, le bandeau affiche **DRAWDOWN SOUS LE RISQUE MINIMAL**.
- Les valeurs par défaut sont 50 $ (Signature) et 200 $ (Rapide). Ajuste-les à ton stop réel.

---

## Données conservées dans le navigateur

- **Conservés** : les réglages de chaque compte et de chaque phase (drawdown initial, objectifs, horaires, pertes d'affilée, etc.), ainsi qu'une pause en cours.
- **Jamais conservés** : le drawdown restant, le gain cumulé, les trades de la séance et les statistiques. Recharger la page ou changer d'appareil repart d'une saisie vide.

Il n'y a aucune synchronisation entre appareils.

---

## Changelog

### v22 (29/11/2026)
- L'outil s'appelle maintenant **Tiens le Cap** : titre de la page, nom sous l'icône de l'écran d'accueil, pied de page et nom du fichier (`Tiens_le_Cap_v22.html`).
- Aucun changement de calcul. Tes réglages enregistrés sont conservés.

### v21 (29/11/2026)
- Rapide EOD 50K : l'objectif du jour par défaut passe à **30 % de l'objectif, soit 900 $**, ce qui correspond à la consistance maximale. Rien à régler : 900 $ les trois premiers jours, puis le reste (300 $) le dernier jour, calculé automatiquement.
- Les réglages déjà enregistrés à 25 % sont passés automatiquement à 30 %.

### v20 (29/11/2026)
- Le **risque minimal s'applique désormais partout**. L'outil ne propose plus de trades de 5 ou 10 $, ni près de l'objectif d'évaluation, ni près de l'objectif du jour, ni après une perte inférieure au minimum.
- Nouveau bandeau **DRAWDOWN SOUS LE RISQUE MINIMAL** quand le drawdown restant ne permet plus un trade à 1 micro avec le stop habituel.
- Libellé clarifié : « Risque minimal par trade ($) = 1 micro × ton stop habituel ».

### v19 (29/11/2026)
- Le champ « Profit total du compte » s'appelle maintenant **« Gain cumulé depuis l'ouverture »**, et « Dont profit du jour » devient **« Dont gain du jour »**.
- Ajout d'une **explication avec un exemple** sous les champs du bloc Compte. Elle s'adapte au compte choisi : un exemple pour le drawdown statique (Signature), un autre pour le drawdown suiveur (Rapide).
- Vocabulaire harmonisé partout : récapitulatif, alertes, bandeau, règles et carte de progression.

### v18 (29/11/2026)
- Saisie avec les **termes des prop firms** : **Drawdown restant** et **gain cumulé** remplacent les champs Solde de départ, Solde actuel et Seuil de liquidation.
- Le réglage « Solde de départ » est supprimé.
- Les alertes de cohérence sont reformulées en drawdown : contrôle statique (drawdown initial + gain cumulé), contrôle suiveur et contrôle du verrouillage.
- « Plancher » est remplacé par « drawdown » dans tout l'outil, par exemple « Drawdown verrouillé » ou « Verrouillage du drawdown ».
- « Nouveau compte » remplit maintenant drawdown restant = drawdown initial et gain cumulé = 0.

### v17 (29/11/2026)
- « Corriger le P&L du jour » est remplacé par un **bloc Compte à remplir avant la séance**. Il regroupe le type de compte, la phase, les chiffres de la prop firm, les jours tradés, le meilleur jour et le coussin atteint.
- Il faut maintenant **valider les chiffres** avant de trader. Tant que ce n'est pas fait, le bandeau affiche « SAISIS TON COMPTE » et le GO reste bloqué.
- Une modification d'un chiffre, ou un changement de compte ou de phase, demande une nouvelle validation.
- **L'état du compte n'est plus sauvegardé** d'une séance à l'autre : seuls les réglages sont conservés. Tes réglages de la v16 sont repris automatiquement.
- Ajout d'un **récapitulatif** (drawdown restant, reste à gagner, part au-dessus du drawdown initial, coussin, excédent, verrouillage) et d'**alertes de cohérence**.
- Les trades déjà faits avant l'ouverture de l'outil sont comptés dans la limite de trades du jour. Ils apparaissent sous la forme « N avant ».
- La clôture de journée recalcule le drawdown suiveur à partir de l'état saisi.
- En financé, la ligne affiche maintenant « Retrait possible ce soir ». Le cumul « déjà retiré » est supprimé.
- Les statistiques de réussite (20 derniers trades) ne portent plus que sur la séance en cours.
- « Nouveau compte » est déplacé dans le bloc Compte.

### v16 (29/11/2026)
- Le nombre de trades maximum par jour passe à **illimité par défaut** (0 = illimité). Les anciens réglages à 6 trades sont migrés automatiquement.
- Le numéro de version et la date s'affichent en bas de l'outil.
