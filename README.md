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
