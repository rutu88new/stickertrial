BOT_TOKEN = None  # set via env or override here
OWNER_USER_ID = None  # numeric ID of bot owner
CHANNEL_USERNAME = "@yourchannel"

CATEGORIES = ["Blonde", "Redhead", "MILF", "Brunette", "Teen"]

# sites to scrape: list of dict {name, url_template, pages}
SITES = [
    {"name": "gifcandy", "url_template": "https://gifcandy.net/page/{}/", "pages": 3},
    {"name": "hardgif", "url_template": "https://hardgif.com/page/{}/", "pages": 3},
]