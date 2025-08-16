import os, random
from pathlib import Path
from config import CATEGORIES, SITES, CHANNEL_USERNAME
from db import init_db, mark_used
from scraper import scrape_sites
from processor import process_gif
from telegram_bot import create_pack, add_to_pack, post_preview

STICKER_DIR = Path("stickers")
STICKER_DIR.mkdir(exist_ok=True)

def main():
    init_db()
    gifs = scrape_sites(SITES)
    selected = gifs[:40]
    if not selected:
        print("No GIFs scraped.")
        return

    category = random.choice(CATEGORIES)
    pack_num = random.randint(1, 9999)
    bot_id = os.getenv("BOT_TOKEN").split(":")[0]
    shortname = f"{category.lower()}_{pack_num}_by_{bot_id}"
    title = f"{category} - {CHANNEL_USERNAME} - Pack {pack_num}"

    sticker_files = []
    for i, url in enumerate(selected):
        try:
            out_path = STICKER_DIR / f"sticker_{i}.webp"
            phash = process_gif(url, out_path)
            mark_used(url, str(phash))
            sticker_files.append(out_path)
        except Exception as e:
            print("process error:", e)

    if not sticker_files:
        print("No stickers processed")
        return

    create_pack(shortname, title, sticker_files[0])
    for f in sticker_files[1:]:
        add_to_pack(shortname, f)
    post_preview(shortname, CHANNEL_USERNAME)

if __name__ == "__main__":
    main()