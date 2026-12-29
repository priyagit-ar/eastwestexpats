"""Builds blog/index.html and one page per post from posts/posts.json.
Header, footer and icon sprite are copied from site/index.html so every page stays in sync."""
import html, json, re

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = ROOT + "/"
posts = json.load(open(os.path.join(ROOT, "tools", "posts.json"), encoding="utf-8"))
home = open(SITE + "index.html", encoding="utf-8").read()

sprite = re.search(r'<svg width="0" height="0".*?</svg>\n', home, re.S).group(0)
header = re.search(r'<header class="top">.*?</header>\n', home, re.S).group(0)
footer = re.search(r'<div class="dusk" aria-hidden="true"></div>\n<footer>.*?</footer>\n', home, re.S).group(0)
wa_float = re.search(r'<a class="wa-float".*?</a>\n', home, re.S).group(0)
wa_url = re.search(r'href="(https://wa\.me/[^"]+)"', home).group(1)

BASE = "https://priyagit-ar.github.io/eastwestexpats/"

def localize(fragment, P="../", blog_href="./"):
    """Point in-page links at the home page from a page outside the root index."""
    pre = P or "./"
    f = fragment.replace('href="#top"', f'href="{pre}"').replace('href="#', f'href="{pre}#').replace('src="assets/', f'src="{P}assets/')
    f = f.replace('href="blog/"', f'href="{blog_href}"').replace('href="privacy.html"', f'href="{P}privacy.html"').replace('href="welcome.html"', f'href="{P}welcome.html"')
    f = f.replace(f'<use href="{pre}#', '<use href="#')
    return f

header_b, footer_b = localize(header), localize(footer)
MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]

def nice_date(iso):
    y, m, d = iso[:10].split("-")
    return f"{int(d)} {MONTHS[int(m)-1]} {y}"

def head(title, desc, image, P="../", extra="", url=""):
    """image and url are paths from the site root; shared links need full addresses."""
    return f"""<!DOCTYPE html>
<html lang="en" class="nojs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{BASE}{image}">
<meta property="og:url" content="{BASE}{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{BASE}{url}">
<meta name="theme-color" content="#1E3F8F">
<link rel="icon" type="image/png" href="{P}assets/favicon.png">
<link rel="stylesheet" href="{P}assets/site.css">
<script>document.documentElement.className='js'</script>{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{sprite}{header_b}"""

def tail(P="../", footer=None):
    return f"{footer or footer_b}{wa_float}<script src=\"{P}assets/site.js\" defer></script>\n</body>\n</html>\n"

def render_blocks(blocks):
    out, in_list = [], False
    for tag, text in blocks:
        if text.lower().startswith("updated:"):
            continue
        if tag == "li":
            if not in_list:
                out.append("<ul>"); in_list = True
            label, sep, rest = text.partition(" : ")
            item = f"<b>{html.escape(label)}</b>: {html.escape(rest)}" if sep else html.escape(text)
            out.append(f"  <li>{item}</li>")
            continue
        if in_list:
            out.append("</ul>"); in_list = False
        t = html.escape(text)
        if tag == "p" and text.startswith("Tip:"):
            out.append(f'<p class="tip"><b>Tip:</b>{t[4:]}</p>')
        elif tag in ("h2", "h3"):
            out.append(f"<{tag}>{t}</{tag}>")
        else:
            out.append(f"<p>{t}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)

def summary(blocks):
    for tag, text in blocks:
        if tag == "p" and not text.lower().startswith("updated:"):
            return (text[:180].rsplit(" ", 1)[0] + "...") if len(text) > 180 else text
    return ""

order = sorted(posts.items(), key=lambda kv: kv[1]["date"], reverse=True)
words = lambda b: sum(len(t.split()) for _, t in b)

for slug, p in order:
    mins = max(1, round(words(p["blocks"]) / 220))
    body = f"""<main id="main">
  <div class="post-hero">
    <div class="wrap">
      <a class="crumb" href="./">All posts</a>
      <h1>{html.escape(p["title"])}</h1>
      <p class="meta">Jeena Kurian-Mathews, {nice_date(p["date"])}, {mins} min read</p>
      <img class="post-cover" src="../assets/blog/{slug}.jpg" alt="" width="1200" height="686">
    </div>
  </div>
  <article class="prose">
{render_blocks(p["blocks"])}
  </article>
  <div class="post-cta">
    <h2>Have a question about your own situation?</h2>
    <p>Send a WhatsApp message and we'll help you work out the next step.</p>
    <a class="btn btn-wa" href="{wa_url}" target="_blank" rel="noopener"><svg aria-hidden="true"><use href="#i-wa"/></svg>Chat on WhatsApp</a>
  </div>
</main>
"""
    page = head(f'{p["title"]} | East West Expat Services', summary(p["blocks"]), f"assets/blog/{slug}.jpg", url=f"blog/{slug}.html") + body + tail()
    open(f"{SITE}blog/{slug}.html", "w", encoding="utf-8").write(page)

cards = "\n".join(
    f"""      <a href="{slug}.html">
        <img src="../assets/blog/{slug}.jpg" alt="" width="1200" height="686" loading="lazy">
        <h2>{html.escape(p["title"])}</h2>
        <p>{html.escape(summary(p["blocks"]))}</p>
        <p class="meta">{nice_date(p["date"])}, {max(1, round(words(p["blocks"]) / 220))} min read</p>
      </a>""" for slug, p in order)

index = head("Blog | East West Expat Services", "Practical tips for Indian expats settling in the Netherlands: housing, paperwork and daily life.", "assets/social-card.jpg", url="blog/") + f"""<main id="main">
  <div class="blog-top">
    <div class="wrap">
      <h1>Blog</h1>
      <p>Practical tips for settling in the Netherlands, from housing to paperwork to everyday life.</p>
    </div>
  </div>
  <div class="tiles" aria-hidden="true"></div>
  <section>
    <div class="wrap">
      <div class="posts">
{cards}
      </div>
    </div>
  </section>
</main>
""" + tail()
open(f"{SITE}blog/index.html", "w", encoding="utf-8").write(index)
print("built", len(order), "posts")

# ---------- Root-level simple pages ----------
def root_page(fname, title, desc, body, base_tag=False, image="assets/social-card.jpg"):
    P = ""
    hdr = localize(header, P="", blog_href="blog/")
    ftr = localize(footer, P="", blog_href="blog/")
    h = head(title, desc, image, P="", url=fname).replace(header_b, hdr)
    if base_tag:
        h = h.replace('<meta charset="utf-8">', f'<meta charset="utf-8">\n<base href="{BASE}">', 1)
    open(SITE + fname, "w", encoding="utf-8").write(h + body + tail(P="", footer=ftr))

root_page("privacy.html", "Privacy and accessibility | East West Expat Services",
  "How East West Expat Services handles your information, and our commitment to an accessible website.", """<main id="main" class="page">
  <h1>Privacy and accessibility</h1>
  <p>Last updated: 29 December 2026</p>
  <h2>Who we are</h2>
  <p>East West Expat Services is run by Jeena Kurian-Mathews, Buitenhof 17, 1421 LA Uithoorn, the Netherlands. You can reach us at <a href="mailto:kurian.jeena@gmail.com">kurian.jeena@gmail.com</a> or <a href="tel:+31614793121">+31 6 1479 3121</a>.</p>
  <h2>This website</h2>
  <p>This website does not use cookies, analytics or tracking, and it has no forms. It does not collect any personal information while you browse.</p>
  <p>The fonts and images are served from this website itself. Links to WhatsApp and Google Maps open those services, which have their own privacy policies.</p>
  <h2>When you contact us</h2>
  <p>If you message us on WhatsApp, email or phone us, we receive the details you choose to share, such as your name, contact details and information about your situation. We use them only to reply to you and to provide the help you ask for. We do not sell or share them for marketing.</p>
  <p>We keep your information only as long as we need it to help you, or as long as the law requires. You can ask us at any time to see, correct or delete the information we hold about you. If you are unhappy with how we handle it, you can contact the Dutch data protection authority (Autoriteit Persoonsgegevens).</p>
  <h2>Accessibility</h2>
  <p>We want everyone to be able to use this website. It is built to work with screen readers and keyboard navigation, uses readable text sizes and colour contrast, and switches off animations if your device is set to reduce motion.</p>
  <p>If something on the site is hard to use, please tell us on WhatsApp or by email and we will fix it.</p>
</main>
""")

root_page("404.html", "Page not found | East West Expat Services", "This page could not be found.", """<main id="main" class="notfound">
  <img class="lost" src="assets/art/boat.svg" alt="" width="306" height="94">
  <h1>This page doesn't exist</h1>
  <p>It may have moved when we updated our website. Everything is still here on the home page.</p>
  <div class="actions">
    <a class="btn btn-ghost" href="./">Go to the home page</a>
    <a class="btn btn-ghost" href="blog/">Read the blog</a>
  </div>
</main>
""", base_tag=True)
print("built privacy.html and 404.html")

root_page("welcome.html", "New to the Netherlands? Quiz, checklist and survival Dutch | East West Expat Services",
  "Are you ready for Dutch life? Take the 10-question quiz, tick off your first month checklist and learn survival Dutch.",
  open(os.path.join(ROOT, "tools", "welcome_body.html"), encoding="utf-8").read(), image="assets/social-quiz.jpg")
print("built welcome.html")
