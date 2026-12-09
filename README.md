# Tiens le Cap

*Le cap vers le financé et les payouts, la discipline pour y arriver.*

Outil de gestion du risque pour les comptes de prop firm, en phase d'**évaluation** comme en phase **financée**. Il calcule le risque à prendre sur chaque trade, surveille le drawdown et applique tes règles de discipline : fenêtre de l'Open US, pertes d'affilée, nombre de trades et objectif du jour.

Version actuelle : **v54** (09/12/2026)

---

## Installation

L'outil tient dans un seul fichier HTML : `Tiens_le_Cap_v54.html`. Le fichier référence aussi `manifest.webmanifest`, `apple-touch-icon.png` et `icon-192.png` pour l'icône et le mode application ; s'ils sont absents, l'outil fonctionne quand même.

- **Ordinateur** : ouvre le fichier dans ton navigateur.
- **iPhone** : ouvre le fichier dans Safari, puis Partager → « Sur l'écran d'accueil ». L'icône créée lance l'outil en plein écran, sans la barre de Safari.
- **Android** : bouton « Plein écran » en bas de la page, ou « Ajouter à l'écran d'accueil » dans le navigateur.

---

## Utilisation avant chaque séance

Avant de trader, tu recopies les chiffres affichés par ta prop firm. Depuis la v50, l'outil garde ta séance dans le navigateur (voir « Données conservées et sauvegarde ») : si tu recharges la page ou ouvres une nouvelle version le même jour, tu retrouves ta série de trades.

1. Ouvre le bloc **Compte** en haut de la page.
2. Choisis le **type de compte** (Signature, Rapide EOD 50K ou Rapide EOD 25K) et la **phase** (Évaluation ou Financé).
3. Renseigne :
   - **Drawdown restant ($)** : ce que tu peux encore perdre avant de griller le compte.
   - **Gain cumulé depuis l'ouverture ($)** : ton P&L total depuis l'ouverture du compte. Il peut être négatif.
   - **Dont gain du jour ($)** et **Trades déjà faits aujourd'hui** : seulement si tu as déjà tradé aujourd'hui.
   - En **évaluation Rapide** : **Jours déjà tradés** et **Meilleur jour** (hors aujourd'hui), pour la règle de consistance.
   - En **financé** : la case **Coussin déjà atteint une fois**.
   - Le **N° de compte** (facultatif), à saisir une fois par compte et par phase pour ne pas confondre tes comptes. Il s'affiche dans le titre du bloc Compte.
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

1. Saisis le **RR net du setup**. L'outil affiche le **risque proposé en dollars**. Le nombre de contrats se déduit sur ta plateforme à partir du stop posé sur la structure du marché : contrats = partie entière de risque ÷ (ticks du stop × valeur du tick), sans dépasser la taille max. Rappel : 1 tick vaut 0,50 $ en micro (MNQ) et 5 $ en mini (NQ), et 1 mini = 10 micros. Depuis la v51, il n'y a plus de champ « stop technique » ni de bascule Micro / Mini dans l'outil.
2. Quand le setup est complet, clique sur **✓ Setup complet et valide**.
3. Après le trade, clique sur **Gagné** ou **Perdu**. Tu peux corriger le risque réel ou le gain réel dans les petits champs « réel ». Si tu es entré hors plan, coche **Trade hors plan** avant d'enregistrer (voir plus bas).
4. En fin de journée, clique sur **Clôturer la journée**. Sur un drawdown suiveur, l'outil recalcule alors le drawdown. En financé, il affiche le montant à retirer.

### Trades hors plan

Chaque trade enregistré peut être marqué **hors plan** (case à cocher avant d'enregistrer, avec le gain ou la perte réels saisis). Une perte réelle supérieure de plus de 10 % au risque proposé est marquée automatiquement (« risque dépassé »).

Un trade hors plan, gagnant ou perdant, déclenche :
- une **pause** de la durée habituelle, avec verrouillage du compte sur la plateforme ;
- un bandeau **DÉRIVE ENREGISTRÉE** et l'obligation d'appuyer sur **« J'ai noté pourquoi : je reprends »** (carte dédiée, toujours visible, avec compte à rebours pendant la pause) avant de valider un nouveau setup ;
- l'arrêt de la séance à **2 trades hors plan** dans la journée.

Un gain hors plan est traité comme une perte, parce qu'il renforce le réflexe. L'historique de la séance distingue ces trades (⚠, pointillés) et affiche les gagnants et perdants dans le plan contre hors plan.

### Retraits à tout moment (Signature)

Sur le Signature, la prop firm autorise les retraits à tout moment, à partir de 250 $. En financé, l'outil affiche le **retrait possible maintenant** (règle du jour calculée sur le gain du jour et le drawdown restant avant les retraits du jour, moins ce qui est déjà retiré). Après un retrait chez la prop firm, clique sur **J'ai retiré** pour mettre à jour le drawdown restant et le compteur du jour. Après un rechargement de la page, ressaisis le retiré du jour si besoin. Sur le Rapide, les retraits se font en fin de journée.

### Ajuster le drawdown en cours de séance

Les frais peuvent créer un décalage entre l'outil et ta plateforme. Dans ce cas, ouvre **« Ajuster le drawdown »** sous la carte de progression, saisis le drawdown restant affiché par ta prop firm et clique sur **Ajuster**. L'écart est imputé au gain du jour, comme des frais, et les trades de la séance sont conservés.

Dans le bloc Compte aussi, modifier le drawdown restant décale automatiquement le gain cumulé et le gain du jour du même montant.

Le bouton **Nouveau compte** remplit les champs pour un compte neuf : drawdown restant = drawdown initial, gain cumulé = 0.

Le bouton **Thème** bascule entre l'affichage clair et sombre (sombre par défaut, le choix n'est pas mémorisé).

---

## Risque minimal par trade

Le réglage **Risque minimal par trade ($)** est le plus petit risque que l'outil te proposera. Il correspond à **1 micro × ton stop habituel**. Sur le MNQ, 1 point vaut 2 $ (4 ticks de 0,50 $). Avec un stop de 25 points, le risque minimal est donc de 50 $.

- Le risque proposé ne descend jamais sous ce montant, même près de l'objectif d'évaluation ou de l'objectif du jour. Si tu dépasses un peu l'objectif, ce n'est pas grave : la limite de gain du jour réglée sur la plateforme coupe le trade.
- **Exception de survie :** le risque ne dépasse jamais **20 % du drawdown restant** (5 pertes de marge au minimum). Quand ce plafond passe sous le risque minimal, le bandeau affiche **ZONE CRITIQUE** et indique le stop maximal accepté avec 1 micro, par exemple 130 ticks pour 65 $ de risque.
- Les valeurs par défaut sont 50 $ (Signature), 100 $ (Rapide 50K) et 50 $ (Rapide 25K). Ajuste-les à ton stop réel.

---

## Coussin et taille max en financé

**Rapide 50K EOD (règles réelles)**
- **Pas de limite de perte du jour**, drawdown suiveur à la clôture de 2 000 $ (verrouillé à +100 $), buffer de 2 100 $.
- **Coussin minimum de 1 000 $**, puis **coussin progressif** : 50 % du gain du jour se retire, le reste fait grossir la taille jusqu'à **3 contrats (30 micros)**, soit 3 000 $ de risque par trade vers 30 000 $ de drawdown restant. Au-delà, tout l'excédent se retire.
- **Payout minimum de 500 $**, payouts quotidiens, partage de 90 %, retrait max de 10 000 $ par jour.

**Rapide 25K EOD (règles de la fiche, réglages mis à l'échelle du 50K)**
- **Pas de limite de perte du jour**, drawdown suiveur à la clôture de 1 000 $ (verrouillé à +100 $), buffer de 1 100 $.
- **Coussin minimum de 500 $** (choix de l'outil), puis **coussin progressif** : 50 % du gain du jour se retire, le reste fait grossir la taille jusqu'à **2 contrats (20 micros)**, soit 1 000 $ de risque par trade vers 10 000 $ de drawdown restant. Au-delà, tout l'excédent se retire.
- **Payout minimum de 500 $**, payouts quotidiens, partage de 90 %, retrait max de 5 000 $ par jour (choix de l'outil, non indiqué sur la fiche).

**Signature 10K (règles réelles)**
- **Coussin minimum de 1 000 $** (soit 1 500 $ de drawdown restant : atteindre ce niveau ne déclenche aucun retrait, seul ce qui le dépasse peut se retirer), puis **coussin progressif** : 50 % de la part du gain du jour située entre 1 500 $ et le **coussin plein de 2 000 $** se retire, le reste fait grossir la taille. Au-delà, tout l'excédent se retire.
- **Risque max par trade en position pleine : 200 $** (réglage dédié, depuis la v45). Coussin plein = risque max en position pleine ÷ risque de croisière (200 $ ÷ 10 % = 2 000 $). Le nombre de contrats se déduit du stop, plafonné à **10 micros**.
- **Revue toutes les 20 trades** : si 3 trades ou plus ont demandé plus que ce risque max à pleine taille, le risque max monte de 50 $ (coussin plein + 500 $).
- **Payout minimum de 250 $**, retraits à tout moment, partage de 80 %, pas de limite de perte du jour.

Sous le payout minimum, rien n'est retiré le soir et la somme reste dans le coussin.

Le retrait partiel ne porte jamais sur ce qui sert à remonter jusqu'au coussin minimum : seule la part du gain du jour située au-dessus du coussin minimum est partagée (50 % par défaut), plus tout ce qui dépasse le coussin plein (règle corrigée en v53).

---

## Calibrage et simulations

Le calibrage est décrit dans la fiche intégrée et se rejoue avec `Tiens_le_Cap_simulations.py` (Python 3 avec numpy) :

```
python3 Tiens_le_Cap_simulations.py
```

Le script contient les fonctions de simulation et l'échelle de dégradation. Dans une nouvelle session, donne à l'IA le fichier HTML, ce README, le script et la fiche copiée.

---

## Fiche intégrée (outil autoportant)

En bas de l'outil, **« Fiche des comptes et méthode »** (repliée par défaut) contient :
- les **règles de chaque compte** (évaluation, financé, payouts), tirées des fiches de la prop firm, avec un comparatif côte à côte ;
- les **réglages par défaut** de chaque compte et de chaque phase ;
- la **méthode de calcul** : drawdown statique et suiveur, risque par phase, plafonds, taille de position, coussin et retraits, discipline, résultats des simulations, ce qui n'est pas modélisé ;
- un bouton **« Copier la fiche complète (pour une IA) »**. Colle ce texte, avec le fichier HTML, dans une nouvelle conversation ou chez une autre IA : elle reprend le travail sans que tu aies à tout réexpliquer. Si la copie automatique est bloquée, le texte est affiché dans une zone à sélectionner.

**Ajouter un compte :** une entrée dans `PRE` (réglages) et une dans `RULES` (fiche), dans le code. Le sélecteur de compte, le comparatif et la fiche copiable se mettent à jour tout seuls. La procédure complète est dans la fiche elle-même.

---

## Données conservées et sauvegarde

**Dans le navigateur (localStorage, clé `plan17`)**
- Les **réglages** de chaque compte et de chaque phase, les **numéros de compte** et une **pause** en cours.
- Depuis la v50, l'**état de la séance** : drawdown restant, gain cumulé, trades, série, hors-plan.

**Règle de reprise**
- **Même jour** : tout est restauré tel quel après un rechargement ou une mise à jour de l'outil, sans revalider.
- **Jour suivant**, en **évaluation** et en **financé tant que le coussin n'est pas plein** : l'outil reprend les cumuls (gain cumulé, plancher du drawdown, jours tradés, meilleur jour, coussin atteint) et applique la clôture de la veille si elle n'avait pas été faite. Les retraits de la veille ne sont pas comptés. Un message te demande de comparer avec ta prop firm, de corriger si besoin, puis de valider.
- **Financé avec coussin plein** : départ à zéro, l'historique du jour n'a plus d'intérêt.
- « Même jour » = même date calendaire à Paris.

**Exporter / Importer** (bloc Compte, en bas)
- **Exporter** : télécharge ou partage un fichier `tiens-le-cap-AAAA-MM-JJ.json`.
- **Copier** : met la sauvegarde dans le presse-papiers.
- **Importer un fichier** ou **Coller** : restaure une sauvegarde après confirmation, en remplaçant les données de l'appareil. Une sauvegarde plus ancienne suit la même règle de reprise.
- La sauvegarde contient les réglages, les numéros de compte et l'état des séances.
- À utiliser si le navigateur perd ses données ou si tu changes d'appareil. Ouvrir le fichier depuis un autre emplacement ou un autre navigateur repart aussi d'un stockage vide.

Il n'y a aucune synchronisation automatique entre appareils.

---

## Changelog

### v54 (09/12/2026)
- **Bandeau DÉRIVE ENREGISTRÉE et reprise de la saisie.** Après un trade hors plan, la consigne « marche 5 minutes » apparaissait sans compteur, et la case de reprise était cachée dans la carte du setup (donc introuvable quand cette carte disparaît, par exemple objectif du jour atteint).
- Pendant la pause : le compteur reste affiché dans le bandeau, avec la consigne de te lever et de t'éloigner jusqu'à la fin du compteur (la durée est celle du réglage « Pause », plus de « 5 minutes » en dur).
- Après la pause : le bandeau dit que la pause est terminée. Une **carte dédiée avec un gros bouton « J'ai noté pourquoi : je reprends »** remplace la case à cocher. Pendant la pause, le bouton est grisé et affiche le temps restant.
- Aucun changement de calcul.

### v53 (09/12/2026)
- **Correction du calcul du retrait partiel** (tous les comptes en financé). L'outil retirait 50 % du gain du jour entier, y compris la part qui avait servi à remonter jusqu'au coussin minimum. Exemple sur le Signature : coussin à 1 265 $, gain du jour de 600 $, drawdown restant de 1 865 $. L'outil proposait 300 $ brut, alors que seuls 365 $ sont au-dessus de 1 500 $.
- Règle appliquée maintenant : 50 % de la part du gain du jour située entre le coussin minimum et le coussin plein, plus tout ce qui dépasse le coussin plein. Dans l'exemple : 182 $, sous le minimum de 250 $, donc « Retrait en attente ».
- Aucun changement quand le coussin minimum est déjà atteint en début de journée, ni quand le coussin plein est franchi (cas testés : départ à 1 700 $, 1 800 $ et 1 900 $).
- Le libellé de l'étape devient « Retrait partiel (50 % du gain au-dessus de 1 500 $) ».
- Les simulations de la fiche ont été faites avec l'ancienne règle : l'écart attendu est faible (seule la journée où le coussin minimum est franchi change), mais il n'a pas été remesuré.

### v52 (09/12/2026)
- Correction d'un message trompeur dans la carte « Ton plan » : « Construction du coussin · encore X avant le 1er retrait (1 500 $) » laissait croire qu'un retrait devenait possible en atteignant 1 500 $. Le message indique maintenant « encore X avant le coussin minimum (1 500 $) · les retraits ne portent que sur ce qui le dépasse ». Aucun changement de calcul : les retraits ne se calculent que sur l'excédent au-dessus du coussin minimum, avec le retrait minimum de la prop firm (250 $ sur le Signature).

### v51 (09/12/2026)
- **Champ « Stop technique » supprimé**, ainsi que ce qui en dépendait : la bascule Micro (MNQ) / Mini (NQ), l'affichage du nombre de contrats et le blocage « Stop trop large pour le risque ». L'outil donne le risque proposé en dollars ; le nombre de contrats se déduit sur la plateforme. Le bouton **Perdu** affiche le risque proposé (ou le risque réel saisi).
- Aucun changement du calcul du risque. Le paragraphe « Taille de position » de la fiche intégrée est réécrit.

### v50 (09/12/2026)
- **Sauvegarde de la séance** dans le navigateur : trades, série, hors-plan, drawdown restant et gain cumulé survivent à un rechargement ou à une mise à jour de l'outil le même jour, sans revalidation.
- **Reprise d'un jour à l'autre selon la phase** : évaluation et financé tant que le coussin n'est pas plein reprennent les cumuls après application de la clôture de la veille, avec validation obligatoire ; financé avec coussin plein repart de zéro.
- **N° de compte** saisi à la main, par compte et par phase, affiché dans le titre du bloc Compte.
- **Exporter / Copier / Importer / Coller** : sauvegarde au format JSON pour récupérer les données ou changer d'appareil.
- La fiche intégrée (« Principe », décisions) est mise à jour.

### v45 à v49 (06/12 → 09/12/2026) : documentation reconstituée
Ces versions n'avaient pas été documentées. Le détail ci-dessous vient de la fiche intégrée et du code de la v49 ; il n'est pas découpé version par version.
- **Coussin plein et risque max en position pleine (v45)** : un réglage direct remplace le calcul de la v44 (10 micros × 50 $ ÷ 10 %, soit 5 000 $), qui surestimait le coussin par rapport aux stops réels de 20 à 30 $ par micro. Signature financé : risque max en position pleine 200 $, coussin plein 2 000 $, retraits à partir de 1 500 $. Revue du risque max toutes les 20 trades.
- **Retraits à tout moment sur le Signature** : montant « possible maintenant », bouton « J'ai retiré », minimum de 250 $. Simulation : environ 5 % de retraits en moins qu'en fin de journée, premier payout un jour plus tôt, compte perdu identique.
- **Trades hors plan** : case à cocher, détection automatique du risque dépassé de plus de 10 %, pause, bandeau DÉRIVE ENREGISTRÉE, obligation de noter pourquoi, arrêt à 2 trades hors plan par jour, historique distinct. Justification : dans le journal du 05/12/2026, 48 % des entrées après un raté étaient incomplètes ou hors plan contre 38 % après un gain.
- **Stop technique de nouveau en points** (1 point = 4 ticks, converti en interne), après les ticks des v33 et v34. À un moment entre la v34 et la v49, non documenté ; supprimé en v51.
- Présents dans le code sans avoir été documentés : bouton **Thème** (clair / sombre), balises d'application web (manifest, icônes) et résultats des simulations du 05/12 et du 09/12 dans la fiche intégrée.
- Si tu as les fichiers v45 à v48, je peux rattacher chaque changement à sa version exacte.

### v44 (06/12/2026)
Audit complet du code. Trois défauts corrigés, aucun changement du calcul du risque (comparaison v43 / v44 sur 360 états de compte tirés au hasard, sur les trois comptes et les deux phases : 0 différence).
- **Piège sur les réglages au rechargement.** Les anciennes migrations servent à mettre à jour d'anciens défauts de l'outil vers les nouveaux (par exemple coussin Signature de 1 500 $ passé à 1 000 $, risque Rapide de 5 % passé à 10 %). Elles s'exécutaient à chaque ouverture : un réglage choisi volontairement, mais identique à un ancien défaut, était donc remis à la valeur actuelle au rechargement (cas reproduit : risque de construction de 6 % redevenu 10 %). Les réglages actuels n'étaient pas touchés. Les migrations ne s'exécutent plus qu'une seule fois, à la première ouverture en v44.
- **Champ de réglage vidé.** Quand un champ était vide, l'outil utilisait des valeurs codées en dur qui ne correspondaient pas à celles du compte : par exemple risque « une fois en gain » vidé = 30 % au lieu de 20 % (200 $ devenaient 280 $ sur un exemple), taille max vidée = taille illimitée. L'outil reprend maintenant les valeurs par défaut du compte et de la phase.
- Affichage « −0 $ » après un petit ajustement du drawdown : remplacé par « 0 $ ».
- Contrôles passés sans défaut : clôture de journée (aucun double retrait si on clique plusieurs fois), fenêtre de l'Open US (15:20 inclus, 15:45 exclu, heure d'hiver et d'été), cohérence entre le montant de retrait affiché, le bouton et l'état après clôture (Signature, Rapide 25K et 50K).

### v43 (05/12/2026)
- Aucun changement de calcul ni de réglage. La **fiche intégrée** (« Fiche des comptes et méthode ») garde maintenant la mémoire du calibrage, copiée avec le bouton « Copier la fiche complète (pour une IA) » : principe et décisions, échelle de dégradation du système, effet des coussins et des autres leviers testés, source des chiffres du journal Axiom, et procédure pour rejouer les simulations.
- Nouveau fichier **`Tiens_le_Cap_simulations.py`** (Python avec numpy) : rejoue les tableaux de l'échelle pour l'évaluation Signature et le financé Signature, Rapide 25K et Rapide 50K.
- Décision : l'outil se dimensionne sur le système dégradé (plancher de 50 % de gagnants et 1,8 R), pas sur le réel du journal. Réglages et coussins inchangés pour tous les comptes et toutes les phases.

### v42 (04/12/2026)
- Correction : après une perte, le plafond « jamais plus gros après une perte » est maintenant le **risque prévu du trade perdu** (ou sa perte réelle si elle est plus grande), et non la perte réelle. Avant, une petite perte (par exemple 44 $ saisis dans le champ « réel » alors que 190 $ étaient proposés) faisait tomber le risque suivant au minimum de 50 $, puis il remontait après un gain, ce qui freinait la progression.
- Quand ce plafond réduit le risque, un message l'indique sous le risque proposé (« Plafonné par ton dernier trade perdu »).
- Inchangé : le plafond de 20 % du drawdown restant, la baisse du risque après de vraies pertes pleines, la pause après des pertes d'affilée. Exemple avec 1 000 $ de drawdown restant et 500 $ de gain cumulé : 200 $, puis 160 $ et 130 $ après deux pertes pleines, comme avant. Après une perte de 40 $ saisie en réel : 190 $ au lieu de 50 $.

### v41 (03/12/2026)
- Nouveau compte : **Rapide EOD 25K**, disponible dans le sélecteur de compte, avec sa fiche de règles (évaluation, financé, payouts) dans « Fiche des comptes et méthode ».
- Règles tirées de la fiche de la prop firm : objectif de 1 500 $, drawdown de 1 000 $ EOD suiveur, pas de limite de perte du jour, 2 contrats (micro scaling 10:1, soit 20 micros), consistance de 30 % en évaluation, payouts quotidiens, minimum de 500 $, partage de 90 %, profit net de 250 $ entre deux payouts (non modélisé), buffer de 1 100 $.
- Réglages par défaut choisis dans l'outil, à l'échelle du Rapide 50K : verrouillage à +100 $, 4 jours minimum (à confirmer), risque minimal de 50 $, coussin minimum de 500 $, retrait max de 5 000 $ par jour.
- Aucun changement de calcul. Les réglages déjà enregistrés sont conservés. Le 25K n'a pas encore de simulation propre : ses réglages reprennent les proportions du 50K.

### v40 (02/12/2026)
- Nouvelle **fiche intégrée** (« Fiche des comptes et méthode ») : règles de chaque compte, comparatif, réglages par défaut, méthode de calcul, procédure pour ajouter un compte, et bouton pour copier la fiche complète à destination d'une IA.
- Le **sélecteur de compte est généré** à partir des comptes déclarés dans le code : ajouter un compte ne demande plus de toucher au HTML.
- Correction : après une perte plus petite que le risque proposé (stop serré limité par la taille max), le plafond « jamais plus gros après une perte » ne s'applique plus. Le risque proposé est maintenant le même que tu aies suivi la séance dans l'outil ou ressaisi ton compte (0 écart sur 144 cas testés, avec et sans stop saisi).
- Ne sont pas modélisés et sont signalés dans la fiche : profit net exigé entre deux payouts (Rapide), buffer requis de 2 100 $, plafond de gain du jour du Signature.

### v39 (01/12/2026)
- Correction : le plan Rapide 50K EOD utilisé **n'a pas de limite de perte du jour**. La limite est remise à 0 (le réglage reste disponible pour un autre plan).
- Financé Rapide : retour au **coussin progressif** (coussin minimum de 1 000 $, 50 % du gain du jour retiré, taille jusqu'à 30 micros), avec le **payout minimum de 500 $**.
- Pourquoi : en simulation sur 120 jours sans limite du jour (50 % de trades gagnants), environ 160 000 $ retirés avec un premier payout vers le jour 17, contre environ 73 000 $ (jour 24) avec un coussin fixe de 5 000 $ et 117 000 $ (jour 28) avec 10 000 $.
- Réglages déjà enregistrés mis à jour automatiquement.

### v38 (01/12/2026)
- Rapide 50K EOD : intégration des règles réelles du compte.
  - Nouvelle **limite de perte du jour (1 000 $)**, en évaluation comme en financé. Le risque proposé ne dépasse jamais ce qu'il reste de la limite du jour, et un bandeau s'affiche quand la limite est atteinte.
  - **Payout minimum de 500 $**.
  - **Coussin fixe de 5 000 $**, tout l'excédent retiré, au lieu du coussin progressif. Avec la limite du jour, le risque par trade plafonne à 1 000 $ : grossir le coussin au-delà ne sert plus à rien. Avec le payout minimum de 500 $, retirer seulement la moitié du gain du jour bloquerait la plupart des retraits.
- Signature : le plafond de retrait de 5 000 $ par jour est retiré. Le « daily profit cap » de 5 000 $ est un plafond de gain de trading, pas de retrait.
- Pourquoi 5 000 $ : en simulation sur 120 jours (50 % de trades gagnants, 3 trades par jour), environ 65 000 $ retirés avec un premier payout vers le jour 23, contre environ 35 000 $ (jour 15) avec 1 000 $ de coussin et 52 000 $ (jour 20) avec 3 000 $. Au-delà de 5 000 $, le gain devient faible. Aucun compte perdu grâce à la limite du jour.
- Réglages déjà enregistrés mis à jour automatiquement.

### v37 (01/12/2026)
- Signature 10K : intégration des règles réelles du compte, avec une **position max de 10 micros** (évaluation et financé), un **payout minimum de 250 $**, un plafond de gain de **5 000 $ par jour** en financé et un partage de 80 %.
- Financé Signature : **coussin minimum de 1 000 $**, puis **coussin progressif** (50 % du gain du jour retiré, le reste fait grossir la taille jusqu'à 10 micros). Au-delà de la taille max, tout l'excédent se retire.
- Nouveau réglage **Retrait minimum ($)** : sous ce montant, rien n'est retiré le soir et la somme reste dans le coussin (250 $ sur Signature, aucun sur Rapide).
- Le calcul de taille avec le stop en ticks respecte la limite de 10 micros sur Signature.
- Pourquoi : en simulation sur 120 jours (50 % de trades gagnants), les retraits passent d'environ 23 000 $ à 42 000 $, avec le même premier payout (jour 15) et le même risque de perte (0,1 %).
- Les réglages déjà enregistrés sont mis à jour automatiquement.

### v36 (01/12/2026)
- Évaluation Rapide : le **risque max passe de 10 % à 15 % du drawdown restant**, soit 300 $ au lieu de 200 $ avec 2 000 $ de drawdown. Les réglages déjà enregistrés à 10 % sont mis à jour automatiquement.
- Pourquoi : en simulation (objectif 900 $ par jour, 6 trades max par jour, gain moyen 1,8 R), l'évaluation se valide en 7 jours médians au lieu de 8 à 50 % de trades gagnants, et en 9 au lieu de 12 à 45 %. Le taux de réussite reste à 97–100 %. À 20 %, le gain de temps devient faible (6 jours) pour plus d'échecs quand les stats baissent.

### v35 (01/12/2026)
- Évaluation Signature : le **risque une fois en gain passe de 30 % à 20 % du drawdown restant**. Les réglages déjà enregistrés à 30 % sont mis à jour automatiquement.
- Pourquoi : 30 % dépasse le Kelly complet (environ 22 % pour 50 % de trades gagnants à 1,8 R). En simulation, 20 % divise par 8 les évaluations ratées à 50 % de trades gagnants (0,2 % contre 1,6 %) et par 2,5 à 45 % (4,8 % contre 12,2 %), pour seulement 3 trades de plus en médiane (16 contre 13).
- Le risque de départ (20 % du drawdown initial, soit 100 $) ne change pas.

### v34 (01/12/2026)
- La taille se calcule **entièrement en micros ou entièrement en minis**, au choix (boutons Micro (MNQ) / Mini (NQ) sous le stop). Il n'y a plus de mélange minis + micros. Le choix est mémorisé.
- L'autre contrat est affiché en dessous pour comparer. Si le stop est trop large en mini, l'outil bloque l'entrée et indique la taille possible en micro.
- La taille max reste de 30 micros, soit 3 minis.

### v33 (01/12/2026)
- Le stop technique se saisit maintenant **en ticks** au lieu de points, ce qui est plus précis.
- La taille s'affiche en **minis + micros**, par exemple « 2 minis + 4 micros (24 micros) ». 1 tick = 0,50 $ en micro (MNQ) et 5 $ en mini (NQ), soit 1 mini = 10 micros.
- Le réglage « Valeur du point » devient **Valeur du tick pour 1 micro** (0,50 $ par défaut).
- Le bandeau de zone critique indique le stop maximal en ticks.

### v32 (01/12/2026)
- Nouveau champ **Stop technique (points)** sous le RR. L'outil calcule le **nombre de micros à empiler** sans dépasser le risque proposé (arrondi en dessous) et affiche le risque réel correspondant. La perte max, le gain probable et les boutons Gagné/Perdu utilisent ce risque réel.
- Si 1 micro dépasse déjà le risque proposé, l'outil affiche « Stop trop large · passe » et bloque la validation du setup.
- Nouveau réglage **Valeur du point pour 1 micro** (2 $ pour le MNQ). La taille max (30 micros sur Rapide) est respectée.
- Le bandeau de zone critique indique le stop maximal accepté avec 1 micro, au lieu d'imposer 1 micro.
- Le champ stop se vide après chaque trade.

### v31 (30/11/2026)
- Sécurité : le risque proposé ne dépasse plus jamais **20 % du drawdown restant**, même si le risque minimal est plus élevé. Exemple sur le Rapide : avec 263 $ de drawdown, l'outil proposait 100 $ (38 %), il propose maintenant 50 $.
- Nouveau bandeau **ZONE CRITIQUE : 1 MICRO** : il indique le stop maximal en points pour 1 micro MNQ, ou te conseille d'arrêter la journée. Il remplace l'ancien bandeau « Drawdown sous le risque minimal ».
- Le risque d'évaluation Signature au-delà de 20 % reste inchangé (30 % du drawdown restant une fois en gain, comme prévu par ses réglages).

### v30 (30/11/2026)
- Correction : la règle « jamais de taille plus grande après une perte » ne s'applique plus quand le trade perdu avait été réduit pour finir l'objectif (objectif d'évaluation, objectif du jour ou jours manquants). Le risque proposé est maintenant le même, que la séance ait été suivie dans l'outil ou que le compte ait été ressaisi.
- Nouveau : **« Ajuster le drawdown »** sous la carte de progression, pour recaler l'outil sur la plateforme (frais, décalage) sans perdre les trades de la séance. L'écart est imputé au gain du jour.
- Dans le bloc Compte, modifier le drawdown restant décale automatiquement le gain cumulé et le gain du jour du même montant, ce qui évite une fausse alerte d'incohérence.

### v29 (29/11/2026)
- Financé Rapide, **coussin progressif** : au-delà du coussin minimum de 1 000 $, **50 % du gain du jour se retire** et 50 % reste pour faire grossir la taille de position, jusqu'à la **taille max de 30 micros (3 minis)**. Une fois la taille max atteinte, tout l'excédent se retire.
- Le **retrait max est plafonné à 10 000 $ par jour** (Rapide).
- Nouveaux réglages : **Taille max (en micros)**, **Part du gain du jour retirée tant que la taille max n'est pas atteinte (%)** et **Retrait max par jour ($)**. Défauts Rapide : 30 micros, 50 %, 10 000 $. Défauts Signature : illimitée, 100 %, illimité, donc aucun changement.
- La carte de progression affiche la **taille en micros** (par exemple « taille ≈ 12 micros sur 30 ») et le drawdown restant à partir duquel la taille max est atteinte.
- Le risque par trade ne dépasse jamais la taille max × le risque minimal (3 000 $ sur Rapide).
- Pourquoi : en simulation sur 120 jours (50 % de trades gagnants, gain moyen 1,8 R), le premier payout arrive dès le jour 13 comme avec un petit coussin, et les retraits sont environ 4 fois plus élevés qu'en retirant tout chaque soir. Le risque de perdre le compte reste d'environ 0,4 %.

### v28 (29/11/2026)
- Financé Rapide : le **coussin à construire passe de 4 000 $ à 1 000 $**. Les payouts commencent au-delà de 3 000 $ de drawdown restant, contre 6 000 $ avant. Les réglages déjà enregistrés à 4 000 $ sont mis à jour automatiquement.
- Pourquoi : en simulation (60 jours, 50 % de trades gagnants, gain moyen 1,8 R), le risque de perdre le compte est le même à partir de 1 000 $ de coussin (environ 0,5 %). Avec 1 000 $, le premier payout arrive vers le jour 13 au lieu du jour 21, et seulement 1 000 $ restent exposés sur le compte au-delà du drawdown initial, au lieu de 4 000 $.

### v27 (29/11/2026)
- Le **retrait possible** affiche maintenant le **brut et le net** pour toi, après le partage avec la prop firm : « Retrait possible ce soir : 600 $ brut → 480 $ net pour toi (80 %) ». Le récapitulatif du bloc Compte et le bouton « Clôturer la journée » affichent aussi le net.
- Nouveau réglage en financé : **Part du trader au payout (%)**. Par défaut, **80 %** sur Signature et **90 %** sur Rapide.
- Le drawdown restant diminue toujours du montant brut retiré, comme sur la plateforme.

### v26 (29/11/2026)
- Le **gain probable** suit désormais le **RR net du setup** : gain probable = risque × RR. Il n'est plus plafonné au gain réel moyen (1,8 R). Le bouton « Gagné » enregistre ce montant, sauf si tu saisis le gain réel dans le champ « réel ».
- Le calcul du risque continue d'utiliser le gain réel moyen (1,8 R) pour estimer ce qu'il faut pour atteindre l'objectif. C'est plus prudent.

### v25 (29/11/2026)
- Rapide EOD 50K, en évaluation comme en financé : le **risque minimal par trade passe de 200 $ à 100 $**, soit un stop de 50 points maximum avec 1 micro MNQ. Les réglages déjà enregistrés à 200 $ sont mis à jour automatiquement.
- Pourquoi : sur un drawdown suiveur, un plancher de 200 $ empêche de réduire la taille après des pertes. En financé, simulation sur 60 jours avec 50 % de trades gagnants : environ 5 % de comptes perdus avec 200 $, contre environ 0,5 % avec 100 $, pour des retraits quasi identiques.

### v24 (29/11/2026)
- Financé Rapide : risque de **10 %** du drawdown restant pendant la construction du coussin comme en croisière, au lieu de 5 %. Les réglages déjà enregistrés à 5 % sont mis à jour automatiquement.
- Réglage calé sur un **demi-Kelly** : environ 11 % pour 50 % de trades gagnants et un gain moyen de 1,8 R. C'est le compromis classique entre croissance et protection : environ 75 % de la croissance maximale, avec une volatilité bien plus faible.
- Simulations sur 60 jours : retraits environ multipliés par deux par rapport à 5 %, avec un risque de perte du compte quasi inchangé.

### v23 (29/11/2026)
- Financé Signature, nouvelles valeurs par défaut :
  - coussin à construire : **1 500 $** au lieu de 2 000 $ (payouts au-delà de 2 000 $ de drawdown restant) ;
  - risque pendant la construction du coussin : **10 %** du drawdown restant au lieu de 6 % ;
  - risque en croisière : **10 %** au lieu de 6 %.
- Les réglages déjà enregistrés aux anciennes valeurs sont mis à jour automatiquement.
- Choix appuyé sur des simulations (gain moyen 1,8 R). Le coussin se construit environ 30 % plus vite, avec le même risque de perdre le compte. En croisière, les retraits augmentent d'environ 60 % et le risque reste négligeable (0,1 % ou moins sur 60 jours).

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
