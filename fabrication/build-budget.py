"""Fabrique « Mon budget » à partir du code de Mes comptes (mode libre : sans mot de passe).
Usage : python3 build-budget.py SOURCE DESTINATION
- SOURCE : dossier de Mes comptes (/home/claude/comptes)
- DESTINATION : dossier publié de Mon budget (son .git est conservé)"""
import sys, os, shutil, re
src, dst = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(HERE, 'mon-budget-icons')
os.makedirs(dst, exist_ok=True)
for name in os.listdir(dst):
    if name == '.git': continue
    p = os.path.join(dst, name)
    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
for name in os.listdir(src):
    if name in ('.git', 'icons', 'README.md', 'fabrication'): continue
    p = os.path.join(src, name)
    (shutil.copytree if os.path.isdir(p) else shutil.copy2)(p, os.path.join(dst, name))
shutil.copytree(ICONS, os.path.join(dst, 'icons'))
shutil.copy2(os.path.join(HERE, 'README-mon-budget.md'), os.path.join(dst, 'README.md'))
app = open(os.path.join(src, 'app.js')).read()
ver = re.search(r"APPV=LIBRE\?'([\d.]+)'", app).group(1)
h = open(os.path.join(dst, 'index.html')).read()
h = h.replace('<html lang="fr" data-ui-key="mc-ui">', '<html lang="fr" data-ui-key="mb-ui" data-mode="libre">', 1)
h = h.replace('<title>Mes comptes</title>', '<title>Mon budget</title>', 1)
h = h.replace(" connect-src 'self' https://api.github.com;", " connect-src 'self';", 1)
h = re.sub(r'(<div class="brand"><img[^>]*>)Mes comptes(</div>)', r'\1Mon budget\2', h)
assert 'data-mode="libre"' in h and '<title>Mon budget</title>' in h and 'Mes comptes</div>' not in h.split('<main')[0]
open(os.path.join(dst, 'index.html'), 'w').write(h)
sw = open(os.path.join(dst, 'sw.js')).read()
sw = re.sub(r"const CACHE='mes-comptes-[\d.]+';", f"const CACHE='mon-budget-{ver}';", sw)
sw = sw.replace("k.startsWith('mes-comptes-')", "k.startsWith('mon-budget-')").replace('/* Mes comptes :', '/* Mon budget :')
assert f"mon-budget-{ver}" in sw and "startsWith('mon-budget-')" in sw
open(os.path.join(dst, 'sw.js'), 'w').write(sw)
m = open(os.path.join(dst, 'manifest.webmanifest')).read()
m = re.sub(r'"name": "[^"]*"', '"name": "Mon budget"', m, count=1)
m = re.sub(r'"short_name": "[^"]*"', '"short_name": "Budget"', m, count=1)
m = re.sub(r'"description": "[^"]*"', '"description": "Comptes et budget sans mot de passe : tout reste sur l\'appareil."', m, count=1)
open(os.path.join(dst, 'manifest.webmanifest'), 'w').write(m)
open(os.path.join(dst, '.nojekyll'), 'w').close()
print('Mon budget', ver, '→', dst)
