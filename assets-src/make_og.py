"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
LOGO = (HERE.parent / "logo.svg").as_uri()
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@400;500;600&family=Zilla+Slab:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#0D0B08;color:#F7EFDF;font-family:'Readex Pro',sans-serif;position:relative}}
.glow{{position:absolute;inset:0;background:radial-gradient(ellipse 50% 70% at 78% 45%,rgba(201,151,62,.28),transparent 70%),radial-gradient(ellipse 40% 50% at 0% 100%,rgba(11,107,53,.35),transparent 70%)}}
.esq{{position:absolute;left:64px;top:56px;width:640px}}
.marca{{display:flex;align-items:center;gap:22px}}
.marca img{{width:150px;height:150px}}
.marca b{{font-family:'Zilla Slab';font-weight:700;font-size:86px;line-height:.9;display:block;letter-spacing:-.01em}}
.marca small{{display:block;font-size:26px;color:#DDB45E;margin-top:10px;font-weight:500}}
h1{{font-family:'Zilla Slab';font-weight:700;font-size:64px;line-height:1;margin-top:42px}}
h1 em{{font-style:italic;font-weight:600;color:#DDB45E}}
p{{font-size:25px;color:#E2D6BC;margin-top:16px;line-height:1.35}}
.selos{{display:flex;gap:12px;margin-top:28px}}
.selos span{{padding:9px 18px;border-radius:999px;border:1.5px solid rgba(201,151,62,.55);font-size:21px;color:#F0D79A;font-weight:500}}
.foto{{position:absolute;right:56px;top:75px;width:440px;height:440px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 7px #0D0B08,0 0 0 10px #C9973E,0 30px 60px rgba(0,0,0,.7)}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:50% 40%}}
.band{{position:absolute;left:0;right:0;bottom:0;height:16px;background:linear-gradient(90deg,#0B6B35 0 20%,#D2232A 20% 50%,#169B62 50% 66.6%,#F7F3EA 66.6% 83.3%,#F08A2B 83.3%)}}
</style></head><body><div class="glow"></div>
<div class="esq"><div class="marca"><img src="{LOGO}"><span><b>Baqkano's</b><small>Portuguese pastéis de nata</small></span></div>
<h1>One is never <em>enough.</em></h1>
<p>Freshly baked every day. Fill a box and order on WhatsApp.</p>
<div class="selos"><span>4.8 on Google</span><span>Rathmines, Dublin 6</span><span>Dundalk</span></div></div>
<div class="foto"><img src="{IMG}/natas-display.jpg"></div><div class="band"></div></body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
