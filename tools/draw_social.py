"""Renders the two pictures that WhatsApp, Facebook and LinkedIn show for a shared link.
Needs playwright and Chrome. Run after draw_hero.py and draw_scenes.py."""
import os

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = "file://" + ROOT + "/assets/"
FONT = f"@font-face{{font-family:R;font-weight:800;src:url({A}fonts/red-hat-display-latin-800-normal.woff2)}}"
BASE = "*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;font:800 60px/1.06 R;letter-spacing:-.02em;color:#14295F}img{display:block;position:absolute}"

# the scene goes in as markup here so the clouds can be left out behind the text
SCENE = open(os.path.join(ROOT, "assets", "art", "hero-wide.svg"), encoding="utf-8").read().replace('width="2400" height="640"', 'width="2000" style="display:block"', 1)

HOME = f"""<style>.c1{{display:none}}{FONT}{BASE}body{{background:linear-gradient(#B9DDF3,#DCEEF8 46%,#FFE8C9)}}</style>
<div style="position:absolute;width:2000px;left:-474px;bottom:-1px">{SCENE}</div>
<div style="position:absolute;right:58px;bottom:88px;width:356px;height:530px">
<img src="{A}art/house-front.svg" style="width:100%">
<img src="{A}jeena-hero.jpg" style="left:10.2%;top:27.4%;width:79.6%;height:57.2%;object-fit:cover;object-position:13% 30%;border-radius:50% 50% 0 0/12% 12% 0 0">
<img src="{A}art/flower-box.svg" style="left:6.75%;top:73.8%;width:86.5%">
<div style="position:absolute;top:89.5%;width:100%;text-align:center;color:#fff;font-size:22px;letter-spacing:0">Jeena Kurian-Mathews</div></div>
<div style="position:absolute;left:56px;top:48px;width:690px;font-size:64px">East West<br>Expat Services<div style="font-size:31px;line-height:1.3;margin-top:18px;letter-spacing:-.005em;color:#1E3F8F">Your bridge between East and West.<br>Help for Indian families settling<br>in the Netherlands.</div></div>"""

def t(n, x, y, r):
    return f'<img src="{A}art/tile-{n}.svg" style="width:168px;left:{x}px;top:{y}px;transform:rotate({r}deg);box-shadow:0 0 0 6px #fff">'

QUIZ = f"""<style>{FONT}{BASE}body{{background:linear-gradient(#B9DDF3,#E4F2FA)}}</style>
<img src="{A}art/street.svg" style="width:2100px;left:-560px;bottom:-26px">
<div style="position:absolute;left:56px;top:46px;width:720px;font-size:74px">Are you ready<br>for Dutch life?<div style="font-size:33px;margin-top:16px;letter-spacing:-.005em;color:#1E3F8F">Take the 2 minute quiz</div></div>
{t("tram", 770, 40, -7)}{t("tea", 948, 22, 5)}{t("bike", 860, 196, 4)}{t("clogs", 1034, 188, -6)}"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
    for name, html in (("social-card", HOME), ("social-quiz", QUIZ)):
        tmp = os.path.join(ROOT, "tools", "_tmp.html")
        open(tmp, "w", encoding="utf-8").write("<!DOCTYPE html><meta charset=utf-8>" + html)
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.goto("file://" + tmp)
        pg.wait_for_timeout(900)
        pg.screenshot(path=os.path.join(ROOT, "assets", name + ".jpg"), type="jpeg", quality=86)
        os.remove(tmp)
    b.close()
