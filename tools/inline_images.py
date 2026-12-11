"""img/ klasöründeki .webp fotoğrafları index.html'in içine gömer.

Böylece sayfa tek dosya olarak da (önizleme, e-posta, farklı dal) fotoğraflarıyla açılır.
Kullanım: python3 tools/inline_images.py
"""
import base64, json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
html_path = root / "index.html"
images = {}
for f in sorted((root / "img").glob("*.webp")):
    images[f.stem] = "data:image/webp;base64," + base64.b64encode(f.read_bytes()).decode()

block = "/* IMAGES:START */\nconst IMG = " + json.dumps(images, indent=0) + ";\n/* IMAGES:END */"
html = html_path.read_text(encoding="utf-8")
html, n = re.subn(r"/\* IMAGES:START \*/.*?/\* IMAGES:END \*/", lambda _: block, html, flags=re.S)
if n != 1:
    raise SystemExit("index.html içinde IMAGES:START/END işaretleri bulunamadı")
html_path.write_text(html, encoding="utf-8")
print(f"{len(images)} fotoğraf gömüldü: {', '.join(images)}")
