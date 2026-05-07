# 🎮 ROBLOX SITE CMS — Guide d'installation

## ✅ Ce que fait ce projet
- Site web **vierge** modifiable en direct
- Code d'accès éditeur : **add mika**
- Sauvegarde **réelle** côté serveur (fichier JSON)
- **Synchronisation en temps réel** pour tous les visiteurs via WebSocket
- Éditeur complet : texte, polices, couleurs, sections, images, liens...

---

## 🚀 Installation dans PyCharm

### Étape 1 — Ouvrir le projet
1. Ouvre **PyCharm**
2. `File → Open` → sélectionne le dossier `roblox_site`

### Étape 2 — Créer un environnement virtuel
1. `File → Settings → Project → Python Interpreter`
2. Clique sur ⚙️ → `Add Interpreter → Add Local Interpreter`
3. Sélectionne `Virtual Environment` → OK

### Étape 3 — Installer les dépendances
Ouvre le **Terminal** en bas de PyCharm et tape :
```
pip install -r requirements.txt
```

### Étape 4 — Lancer le serveur
Dans le terminal :
```
python app.py
```

Ou clique sur le bouton ▶ Run sur `app.py`

### Étape 5 — Ouvrir le site
Ouvre ton navigateur sur :
```
http://localhost:5000
```

---

## 🌍 Hébergement (pour que tout le monde y accède)

### Option A — Réseau local (Wi-Fi)
Le serveur démarre sur `0.0.0.0:5000`
Donne ton IP locale aux autres : `http://192.168.x.x:5000`

### Option B — Internet (gratuit) avec ngrok
1. Télécharge ngrok : https://ngrok.com
2. Dans un 2e terminal :
```
ngrok http 5000
```
3. Partage l'URL `https://xxxx.ngrok.io` à tes amis !

### Option C — Hébergement permanent
- **Railway.app** (gratuit) : Connecte ton GitHub, déploie en 1 clic
- **Render.com** (gratuit) : Idem

---

## 📁 Structure des fichiers
```
roblox_site/
├── app.py              ← Serveur Flask (lancer ça)
├── requirements.txt    ← Dépendances Python
├── site_data.json      ← Sauvegarde du site (créé automatiquement)
└── templates/
    └── index.html      ← Le site complet
```

---

## 🔐 Code d'accès
Le code pour activer l'éditeur est : **add mika**
Pour le changer → ouvre `app.py` ligne 10 : `ACCESS_CODE = 'add mika'`

---

## ❓ Problèmes courants
- **Port déjà utilisé** → Change `port=5000` par `port=5001` dans `app.py`
- **Module not found** → Refais `pip install -r requirements.txt`
- **Page blanche** → Vérifie que Flask tourne bien dans le terminal
