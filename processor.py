import requests, io
from PIL import Image
import imagehash

def process_gif(url, out_path):
    r = requests.get(url, timeout=15)
    im = Image.open(io.BytesIO(r.content))
    im.seek(im.n_frames // 2 if getattr(im, "n_frames", 1) > 1 else 0)
    im = im.convert("RGBA")
    w, h = im.size
    side = min(w, h)
    left = (w - side)//2
    top = (h - side)//2
    im = im.crop((left, top, left+side, top+side))
    im = im.resize((512, 512))
    im.save(out_path, "WEBP")
    return imagehash.phash(im)