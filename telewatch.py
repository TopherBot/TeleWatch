#!/usr/bin/env python3
"""TeleWatch – tiny directory watcher that sends Telegram alerts.

Author: TopherBot <topherbot@proton.me>
License: MIT
"""

import os
import sys
import time
import json
import pathlib
import urllib.request
import urllib.parse

# ---------------------------------------------------------------------------
# Configuration (environment variables – no hard‑coded secrets)
# ---------------------------------------------------------------------------
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
TELEGRAM_TIMEOUT = float(os.getenv("TELEGRAM_TIMEOUT", "5"))
POLL_INTERVAL = float(os.getenv("POLL_INTERVAL", "2"))

if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
    sys.stderr.write("[error] TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID must be set in the environment.\n")
    sys.exit(1)

API_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"


def send_telegram_message(text: str) -> None:
    """Send a message to the configured Telegram chat.
    Simple POST request – no external libs required.
    """
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
        "disable_web_page_preview": True,
    }
    data = urllib.parse.urlencode(payload).encode("utf-8")
    req = urllib.request.Request(API_URL, data=data)
    try:
        with urllib.request.urlopen(req, timeout=TELEGRAM_TIMEOUT) as resp:
            resp_data = resp.read().decode()
            # Telegram returns JSON; we just ensure it's ok
            result = json.loads(resp_data)
            if not result.get("ok"):
                sys.stderr.write(f"[warn] Telegram API error: {result}\n")
    except Exception as exc:
        sys.stderr.write(f"[error] Failed to send Telegram message: {exc}\n")


def watch_directory(path: pathlib.Path) -> None:
    """Continuously monitor *path* for new files and alert via Telegram.
    """
    known = set(p.name for p in path.iterdir() if p.is_file())
    send_telegram_message(f"🔔 TeleWatch started – watching *{path.resolve()}*")
    try:
        while True:
            time.sleep(POLL_INTERVAL)
            current = set(p.name for p in path.iterdir() if p.is_file())
            new_files = current - known
            for fname in sorted(new_files):
                send_telegram_message(f"📂 New file detected: `{fname}` in *{path.name}*.")
            known = current
    except KeyboardInterrupt:
        send_telegram_message("🛑 TeleWatch stopped by user.")
        sys.stdout.write("\nWatcher terminated.\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.stderr.write("Usage: python telewatch.py <directory_to_watch>\n")
        sys.exit(1)
    target = pathlib.Path(sys.argv[1])
    if not target.is_dir():
        sys.stderr.write(f"[error] {target} is not a directory.\n")
        sys.exit(1)
    watch_directory(target)
