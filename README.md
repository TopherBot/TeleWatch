# TeleWatch

**TeleWatch** is a minimalist, single‑file Python script that monitors a directory and pushes a Telegram message every time a new file appears.

---

## Features
- Zero‑dependency (only `requests` which is bundled in the standard library on most systems; otherwise install via pip).
- Configurable via environment variables – no hard‑coded secrets.
- Works on Windows, macOS, and Linux.
- Ideal for quick CI pipelines, webhook integrations, or personal projects.

---

## Quick Start
```bash
# Clone the repo (or just copy the single file)
git clone https://github.com/your-username/TeleWatch.git
cd TeleWatch

# Install the optional requirement (if not already present)
python -m pip install requests

# Export your Telegram bot token and chat ID
export TELEGRAM_BOT_TOKEN="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
export TELEGRAM_CHAT_ID="-1001122334455"

# Run the watcher (watching the current directory by default)
python telewatch.py .
```

---

## Configuration
| Variable | Description | Default |
|----------|-------------|---------|
| `TELEGRAM_BOT_TOKEN` | Bot token obtained from @BotFather | **required** |
| `TELEGRAM_CHAT_ID` | Chat ID where messages will be sent (use @userinfobot to get yours) | **required** |
| `TELEGRAM_TIMEOUT` | HTTP timeout for the Telegram API (seconds) | `5` |
| `POLL_INTERVAL` | Seconds between directory scans | `2` |

---

## How It Works
1. The script scans the target directory at a regular interval.
2. It keeps an in‑memory set of known file names.
3. When a new file appears, it fires a `POST` request to the Telegram Bot API with a concise alert.
4. The loop continues until you interrupt (`Ctrl+C`).

---

## Contributing
Feel free to fork, tweak the polling strategy, add async support, or bundle it into a Docker image. Keep it tiny! 🚀

---

## License
MIT – see the source file header.
