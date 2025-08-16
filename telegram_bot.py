import os, requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_USERNAME = os.getenv("CHANNEL_USERNAME")
OWNER_USER_ID = os.getenv("OWNER_USER_ID")

def create_pack(name, title, first_file):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/createNewStickerSet"
    with open(first_file, "rb") as f:
        files = {"png_sticker": f}
        data = {
            "user_id": OWNER_USER_ID,
            "name": name,
            "title": title,
            "emojis": "😀"
        }
        r = requests.post(url, data=data, files=files)
        print("createNewStickerSet:", r.text)

def add_to_pack(name, filepath):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/addStickerToSet"
    with open(filepath, "rb") as f:
        files = {"png_sticker": f}
        data = {
            "user_id": OWNER_USER_ID,
            "name": name,
            "emojis": "😀"
        }
        r = requests.post(url, data=data, files=files)
        print("addStickerToSet:", r.text)

def post_preview(shortname, channel_username):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    text = "New sticker pack: https://t.me/addstickers/" + shortname
    requests.post(url, data={"chat_id": channel_username, "text": text})