#!/usr/bin/env python3
"""EURO LIVE AI - prototype Termux/TikTok LIVE voice assistant."""
import argparse, asyncio, json, shutil, time, urllib.request
from TikTokLive import TikTokLiveClient
from TikTokLive.events import CommentEvent

def post_json(url, payload, timeout=25):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r: return json.loads(r.read().decode())

async def speak(text, enabled):
    if not text or not enabled: return
    if not shutil.which("termux-tts-speak"):
        print("[TTS indisponible] " + text, flush=True); return
    p = await asyncio.create_subprocess_exec("termux-tts-speak", text)
    await p.wait()

async def main():
    p = argparse.ArgumentParser()
    p.add_argument("--username", required=True, help="Pseudo TikTok sans @")
    p.add_argument("--worker", required=True, help="URL du Worker Cloudflare")
    p.add_argument("--silent", action="store_true", help="Ne pas lire les réponses")
    p.add_argument("--idle-seconds", type=int, default=75)
    p.add_argument("--topic-cooldown", type=int, default=180)
    a = p.parse_args(); base = a.worker.rstrip("/")
    with urllib.request.urlopen(base + "/health", timeout=10) as r:
        print("Worker :", r.read().decode(), flush=True)
    client = TikTokLiveClient(unique_id=a.username.lstrip("@"))
    state = {"last": time.monotonic(), "topic": 0.0}
    cooldown = {}

    @client.on(CommentEvent)
    async def on_comment(event: CommentEvent):
        state["last"] = time.monotonic()
        user = getattr(getattr(event, "user", None), "nickname", "Spectateur")
        comment = getattr(event, "comment", "")
        if not comment or time.monotonic() - cooldown.get(str(user).lower(), 0) < 8: return
        cooldown[str(user).lower()] = time.monotonic()
        print(f"[COMMENTAIRE] {user}: {comment}", flush=True)
        try:
            result = await asyncio.to_thread(post_json, base + "/reply", {"comment": comment})
            answer = result.get("reply", "")
            if answer: print("[EURO LIVE AI]", answer, flush=True); await speak(answer, not a.silent)
        except Exception as e: print("[ERREUR réponse]", e, flush=True)

    async def spontaneous():
        while True:
            await asyncio.sleep(5); now = time.monotonic()
            if now-state["last"] < a.idle_seconds or now-state["topic"] < a.topic_cooldown: continue
            state["topic"] = now
            try:
                result = await asyncio.to_thread(post_json, base + "/topic", {"context":"LIVE TikTok en français"})
                topic = result.get("topic", "")
                if topic: print("[SUJET SPONTANÉ]", topic, flush=True); await speak(topic, not a.silent)
            except Exception as e: print("[ERREUR sujet]", e, flush=True)

    task = asyncio.create_task(spontaneous())
    try:
        print("Connexion au LIVE de @" + a.username.lstrip("@"), flush=True)
        await client.start()
    finally: task.cancel()

if __name__ == "__main__":
    try: asyncio.run(main())
    except KeyboardInterrupt: print("Arrêt demandé.")
