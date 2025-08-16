import requests
from bs4 import BeautifulSoup
import random
from db import already_used

def scrape_sites(sites):
    urls = []
    for site in sites:
        for page in range(1, site.get("pages", 1)+1):
            url = site["url_template"].format(page)
            try:
                html = requests.get(url, timeout=10).text
                soup = BeautifulSoup(html, "html.parser")
                for img in soup.find_all("img"):
                    src = img.get("src")
                    if src and src.endswith(".gif") and not already_used(src):
                        urls.append(src)
            except Exception as e:
                print("scrape error from", url, e)
    random.shuffle(urls)
    return urls