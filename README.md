# EURO LIVE AI

Assistant vocal expérimental pour TikTok LIVE : commentaires → réponse IA en français → synthèse vocale Android.

## Architecture
- **Cloudflare Worker + Workers AI** : génération des réponses et des sujets spontanés.
- **Android + Termux** : réception des commentaires avec le connecteur communautaire TikTokLive, appel du Worker et lecture TTS.
- **GitHub Actions** : déploiement du Worker.

> TikTokLive est un connecteur communautaire non officiel : TikTok peut modifier son protocole. L'audio TTS joué sur le téléphone doit être testé en LIVE de test ; Android et TikTok ne garantissent pas que le son interne soit repris par le micro.

## Déploiement Cloudflare
Le Worker `euro-live-ai` a déjà été créé sur Cloudflare. Le dépôt contient maintenant sa source et le workflow GitHub Actions.
Dans **Settings → Secrets and variables → Actions**, ajouter :
- `CLOUDFLARE_API_TOKEN` : jeton Cloudflare autorisé à déployer les Workers.
- `CLOUDFLARE_ACCOUNT_ID` : identifiant du compte Cloudflare.

Ensuite, dans **Actions → Deploy Cloudflare Worker → Run workflow**.

## Installation Android / Termux
Installer Termux:API depuis la même source que Termux, puis exécuter :

```bash
pkg update -y
pkg install python termux-api -y
python -m pip install -r android/requirements.txt
```

Lancer (remplacer le pseudo) :

```bash
python android/live_assistant.py --username TON_PSEUDO_TIKTOK --worker https://euro-live-ai.papaeuro.workers.dev
```

Pour tester sans voix :

```bash
python android/live_assistant.py --username TON_PSEUDO_TIKTOK --worker https://euro-live-ai.papaeuro.workers.dev --silent
```

Ne fournis jamais ton mot de passe TikTok au script.

## Limites de cette première version
- La réception des commentaires dépend du connecteur TikTokLive non officiel.
- La lecture TTS Android peut être audible localement sans être captée par TikTok LIVE.
- La prise de parole spontanée intervient après une période sans commentaire.
- Tester d'abord avec un compte secondaire et un LIVE de test.

## Sécurité
Ne publie aucun jeton Cloudflare, cookie TikTok ou identifiant privé dans le dépôt.


## Studio EURO VR LIVE (prototype 0.1)
Une première interface mobile 3D est disponible dans `studio/index.html`.
- Ouvrir le fichier via GitHub Pages après activation de Pages, ou servir le dossier `studio` depuis Termux.
- Dans Termux : `cd ~/EURO-LIVE-AI && python -m http.server 8080 --directory studio`, puis ouvrir `http://127.0.0.1:8080` dans le navigateur du téléphone.
- Renseigner l'URL du Worker dans le panneau « Connexion IA » pour tester `/health` et `/reply`.
- L'avatar actuel est une maquette 3D procédurale, pas encore le modèle humanoïde VRM final. La synthèse vocale est celle du navigateur Android.
- Le studio est une prévisualisation locale : il ne capture pas encore les commentaires TikTok, les cadeaux, ni ne diffuse l'image dans TikTok LIVE.
