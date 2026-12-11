# Nickname Generator

Use /nick or /nick YourName. Suggestions are ideas only; username availability is not checked.

## Setup

Python 3.10+. Install dependencies with `pip install -r requirements.txt`, set `TELEGRAM_BOT_TOKEN`, then run `python bot.py`. Set `BOT_DB` for the SQLite path where relevant. Never commit tokens or databases.

Run tests: `python -m unittest discover -s tests`.

`/language uz`, `/language ru`, or `/language en` changes the greeting language for the current session. Feature command messages are currently in English.
