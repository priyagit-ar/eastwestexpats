# East West Expat Services website

Static website for East West Expat Services (Uithoorn, NL), hosted on GitHub Pages.

## Structure

- `index.html`: home page (about, services, client stories, how we work, contact)
- `blog/`: blog index and posts (generated)
- `privacy.html`, `404.html`: generated simple pages
- `assets/site.css`, `assets/site.js`: shared styles and motion (the site works fully without JavaScript, and motion is off for visitors who prefer reduced motion)
- `assets/fonts/`: self-hosted Red Hat Display and Source Sans 3 (SIL Open Font License)
- `assets/narain-real-estate-terms.pdf`: Narain Real Estate terms, linked from the Real Estate service
- `welcome.html`: quiz, first month checklist and survival Dutch (generated from `tools/welcome_body.html`; quiz questions are in `assets/welcome.js`)
- `assets/art/`: all illustrations (hero scene, service pictures, Delft tiles, Dutch street, evening skyline), original SVG drawings made for this site
- `tools/draw_hero.py`, `tools/draw_scenes.py`: redraw the illustrations. `tools/draw_social.py` makes the pictures shown when a link is shared (needs Playwright and Chrome)
- `tools/build_pages.py`: rebuilds the blog, welcome, privacy and 404 pages from `tools/posts.json`, reusing the header and footer from `index.html`

## Editing

- Home page text: edit `index.html` directly.
- After changing the header or footer in `index.html`, or adding a post to `tools/posts.json`, run:

```
python3 tools/build_pages.py
```

- WhatsApp and phone links use +31 6 1479 3121 (search for `31614793121` to change it).

## Moving to www.eastwestexpats.com

The site URLs in `index.html` (canonical, Open Graph, structured data), `tools/build_pages.py` (`BASE`), `assets/welcome.js` (`PAGE_URL`), `sitemap.xml` and `robots.txt` point at `https://priyagit-ar.github.io/eastwestexpats/`. When the domain moves, replace that with `https://www.eastwestexpats.com/`, add a `CNAME` file containing `www.eastwestexpats.com`, and set the custom domain under Settings, Pages.
