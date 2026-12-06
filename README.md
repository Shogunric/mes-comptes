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

- `index.html` : écrans et mise en page
- `app.js` : logique, chiffrement, code horaire
- `sw.js` : fonctionnement hors ligne
- `manifest.webmanifest`, `icons/` : installation comme application
- `vendor/qrcode.js` : génération du QR code (bibliothèque MIT de Kazuhiko Arase)
- `fonts/` : police Overpass (licence SIL Open Font License)
