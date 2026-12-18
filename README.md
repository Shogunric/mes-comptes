# Mes comptes

Application personnelle de gestion de comptes bancaires, **privée et chiffrée sur l'appareil**.

- Aucune donnée n'est envoyée sur internet : ce dépôt ne contient que le code de l'application.
- Les données sont chiffrées dans le navigateur (AES-256-GCM, clé dérivée du mot de passe par PBKDF2-SHA-256, 600 000 itérations).
- Ouverture protégée par identifiant + mot de passe + code à 6 chiffres (TOTP) : au choix, un code qui change toutes les heures (appli Aegis Authenticator) ou toutes les 30 secondes (Microsoft Authenticator, Google Authenticator).
- Code de secours en cas d'oubli du mot de passe ou de perte du téléphone.
- Fonctionne hors ligne et s'installe comme une application (PWA) sur PC et téléphone.

## Transférer entre le PC et le téléphone

Réglages → « Télécharger le fichier chiffré », puis sur l'autre appareil : Réglages (ou écran d'accueil) → « Importer un fichier chiffré ».

## Contenu

- `index.html` : écrans et mise en page propres à l’appli
- `base.css` : style commun « Doux et nature » (couleurs, boutons, mode sombre, barre du bas sur téléphone)
- `ui.js` : réglages d’apparence (mode clair/sombre, taille du texte), appliqués dès l’ouverture
- `app.js` : logique, chiffrement, code horaire
- `sw.js` : fonctionnement hors ligne
- `manifest.webmanifest`, `icons/` : installation comme application
- `vendor/qrcode.js` : génération du QR code (bibliothèque MIT de Kazuhiko Arase)
- `fonts/` : police DM Sans (licence SIL Open Font License)

## Nouveautés 1.2.0

- Nouveau look « Doux et nature » : beige, vert sauge, bleu ciel, terracotta et moutarde, police DM Sans, cartes arrondies, nouvelles icônes.
- Mode sombre et taille du texte réglables (Réglages → Apparence), ou bouton lune/soleil en haut.
- Sur téléphone : barre de navigation en bas avec un gros bouton « + » au centre ; les fenêtres s’ouvrent depuis le bas de l’écran.
- Accessibilité : boutons plus grands (44 px minimum), contrastes vérifiés, contour bien visible au clavier, lien « Aller au contenu ».
- Les données et le chiffrement ne changent pas : le coffre existant s’ouvre avec le même identifiant, le même mot de passe et le même code.

## Nouveautés 1.3.0 : prévision vraiment complète, compte par compte

- La prévision de fin de mois compte tout : les opérations récurrentes à venir, les dépenses et revenus notés à l’avance (avec une date future) et les dépenses courantes habituelles (courses, essence…).
- Une dépense notée à l’avance est déduite des dépenses courantes probables : elle n’est jamais comptée deux fois.
- Fiche « Prévision » pour chaque compte (touchez un compte sur l’accueil) : solde du jour, chaque mouvement prévu avec sa date, dépenses courantes probables, solde de fin de mois, point le plus bas et alerte de découvert.
- Courbe de l’accueil affichable pour tous les comptes ou un seul.
- Bouton « + Prévoir » pour noter une dépense à venir ; ces opérations portent l’étiquette « 📌 prévue ».
- Budget : les dépenses déjà prévues apparaissent en hachuré et sont déduites de ce qui reste.

## Nouveautés 1.4.0 : synchronisation automatique entre appareils

- Réglages → **Synchronisation entre appareils** : une copie **chiffrée** du coffre est rangée dans un dépôt GitHub **privé** (par exemple `mes-donnees`). Le PC et le téléphone se mettent à jour tout seuls : à l’ouverture, après chaque modification et toutes les minutes.
- Seule la version chiffrée part sur GitHub : sans le mot de passe, personne ne peut la lire (ni GitHub, ni le créateur de l’appli).
- **Ajouter un appareil** : un QR code à viser avec l’appareil photo du nouvel appareil, puis mot de passe + code. La clé GitHub voyage chiffrée dans le lien.
- Fusion intelligente : chaque élément garde sa date de modification ; les suppressions sont reprises sur les autres appareils ; un changement de mot de passe ou d’appli de code s’applique partout.
- Hors ligne, l’appli marche normalement et rattrape la synchro dès que la connexion revient.
- Préparer GitHub (une seule fois) : un dépôt privé + une clé « fine-grained » limitée à ce dépôt, avec la seule permission **Contents : Read and write**. Mes comptes et Mes mots de passe peuvent partager le même dépôt et la même clé (deux fichiers différents).

## Nouveautés 1.5.0 : page « Mes crédits »

- Nouvelle page **Mes crédits** (menu de gauche sur PC, bouton « Plus » sur téléphone).
- Pour chaque crédit : mensualité, barre de progression, nombre de mensualités payées, total à rembourser, déjà remboursé, **reste à rembourser** et date de la dernière mensualité.
- En haut : reste à rembourser tous crédits confondus, total des mensualités par mois, date à laquelle il n’y aura plus aucun crédit.
- Facultatif : le **montant emprunté**. Avec lui, l’appli affiche le coût du crédit (intérêts et frais) et estime le capital restant dû (ce qu’il faudrait pour solder le crédit aujourd’hui).
- Bouton « + Ajouter un crédit » : pour un crédit commencé il y a longtemps, mettre la date de la toute première mensualité. Ce qui est déjà remboursé est compté, sans ajouter d’anciennes opérations.
- Un résumé apparaît sur l’accueil dès qu’il y a un crédit en cours.
- Avancer la date d’une opération récurrente dans le passé ne recrée plus d’anciennes opérations.
- À mettre à jour sur **tous** les appareils synchronisés (sinon l’ancienne version efface le montant emprunté).

## Nouveautés 1.6.0 : budget plus souple et prévision des mois à venir
- **Budget à 0 €** possible : case vide = pas de limite, **0** = rien à dépenser dans la catégorie.
- **Budgets d’un seul mois** : en haut de la liste des catégories, choisir « Tous les mois » ou « Seulement {mois} » avant de taper les montants. Un 📌 marque les montants propres à un mois ; « Revenir aux budgets habituels » les efface.
- **Prévision des mois à venir** : dans Budget, avancer avec › : rentrées prévues, dépenses prévues (budgets + récurrentes), reste prévu et argent prévu sur les comptes à la fin du mois.
- **Récurrentes à venir en gris** dans Opérations (choisir un mois dans le filtre, les mois à venir y sont proposés). Toucher une ligne grise permet de changer son montant **pour ce mois-là seulement** (ex. pellets à 0 € en juillet) ou pour tous les mois.
- Une récurrente peut valoir **0 €** (gardée en attente, aucune opération créée).
- Le même code fabrique aussi l’appli **Mon budget** (sans mot de passe) : voir le dossier de fabrication.
- À installer sur **tous** les appareils synchronisés.

## Nouveautés 1.7.0 : saisie rapide et appli plus vivante
- **Saisie rapide** : le bouton « + » ouvre un grand montant ; on tape la somme puis on touche une catégorie → c’est enregistré (avec « Annuler » dans le message). Les catégories les plus utilisées sont en premier. « Hier » ou une autre date en un geste ; l’appli se souvient du dernier compte et du type (dépense / rentrée). « Plus d’options » ouvre le formulaire complet (répéter, virement, note).
- **Mouvements** : pages qui apparaissent en douceur, barres qui se remplissent, solde qui défile, fenêtres qui montent du bas (désactivés si le téléphone demande moins d’animations).
- **Anneau du budget** sur l’accueil (part du budget du mois déjà utilisée).
- Textes d’explication raccourcis.

## Nouveautés 1.8.0 : relevé par compte et anti-doublons
- **Relevé par compte** (Opérations) : en haut, une pastille par compte avec son solde. En touchant un compte, chaque opération affiche le **solde après l’opération**, comme un relevé bancaire, y compris les récurrentes et crédits encore à venir (en gris). En haut : solde aujourd’hui et solde prévu en fin de mois.
- **Anti-doublons à la saisie** : avant d’enregistrer une opération déjà notée (même compte, même montant, à 3 jours près) ou qu’une récurrente ajoutera déjà toute seule, l’appli prévient. Toucher à nouveau « Ajouter » l’enregistre quand même. Même chose pour une récurrente ou un crédit qui existe déjà.
- **Doublons possibles** : un bandeau dans Opérations les signale ; « Vérifier » les montre par paires pour supprimer celle en trop, ou « Ce n’est pas un doublon ». Les récurrentes en double sont signalées dans Récurrentes.
- « Afficher toutes les opérations » montre tout l’historique d’un coup.

## Nouveautés 1.8.1 : mises à jour en un toucher
- **Mises à jour en un toucher** : quand une nouvelle version est publiée, elle se télécharge toute seule ; un bandeau « Nouvelle version de l’appli prête » apparaît alors en haut de l’écran. « Mettre à jour » enregistre vos données puis recharge l’appli dans la nouvelle version (avec mot de passe, il faudra le retaper). « × » : la nouvelle version s’ouvrira la prochaine fois.
- L’appli vérifie s’il existe une nouvelle version à l’ouverture, à chaque retour sur l’appli (téléphone) et toutes les 30 minutes.
