# Telegram Sticker Automation Bot

## Features
- Scrape GIFs from configured sites
- Convert into 512x512 Telegram WebP stickers
- Deduplicate with SQLite
- Create new pack of 40 stickers per run
- Post preview link in channel

## Setup
1. Install deps: `pip install -r requirements.txt`
2. Set env vars:
   - BOT_TOKEN
   - OWNER_USER_ID
   - CHANNEL_USERNAME
3. Run: `python main.py`