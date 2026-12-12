# Fabrication de « Mon budget »

« Mon budget » (https://shogunric.github.io/mon-budget/) est fabriqué à partir du code de Mes comptes, en mode « libre » (sans mot de passe, sans synchro, rangement séparé sur l’appareil).

    python3 fabrication/build-budget.py . ../mon-budget

Le script copie le code, met les icônes et le nom de Mon budget, ajoute `data-mode="libre"` dans index.html et règle le service worker (`mon-budget-<version>`). La version de Mon budget est dans app.js : `APPV=LIBRE?'x.y.z':…`.
