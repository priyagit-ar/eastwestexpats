"""Drawing helpers for the site's illustrations. Everything is original, built from code."""
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INK, DEEP = "#1E3F8F", "#14295F"
ORANGE, GREEN, SKY, MAGENTA = "#F28C28", "#6FAE2E", "#1F9BD7", "#D81B78"
LEAF, LEAF_D, LEAF_DD = "#4F9A34", "#2F7A3A", "#1F5B36"
BRICK, BRICK_D, OCHRE, TEAL = "#C4472F", "#9E3524", "#F0A93B", "#1C8C8C"
SKIN, SKIN_D, HAIR = "#A9693F", "#8C5230", "#2A1A1C"
CREAM, WOOD, WOOD_D = "#FFF6E8", "#8A5430", "#5F3820"


def f(n):
    s = f"{n:.1f}"
    return s[:-2] if s.endswith(".0") else s


def P(pts, close=True):
    return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + ("Z" if close else "")


def path(d, fill="none", **k):
    return f'<path d="{d}" fill="{fill}"{attrs(k)}/>'


def attrs(k):
    return "".join(f' {a.rstrip("_").replace("_", "-")}="{v}"' for a, v in k.items())


def rect(x, y, w, h, fill, rx=0, **k):
    r = f' rx="{f(rx)}"' if rx else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"{r} fill="{fill}"{attrs(k)}/>'


def circ(x, y, r, fill, **k):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{attrs(k)}/>'


def ell(x, y, rx, ry, fill, **k):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{attrs(k)}/>'


def line(d, stroke, w, **k):
    k.setdefault("stroke_linecap", "round")
    k.setdefault("stroke_linejoin", "round")
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{f(w)}"{attrs(k)}/>'


def g(body, **k):
    return f"<g{attrs(k)}>{body}</g>"


MOTION_OFF = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def save(name, w, h, body, css="", defs="", par=None):
    style = f"<style>{css}{MOTION_OFF}</style>" if css else ""
    d = f"<defs>{defs}</defs>" if defs else ""
    p = f' preserveAspectRatio="{par}"' if par else ""
    out = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}" width="{f(w)}" height="{f(h)}"{p}>{style}{d}{body}</svg>\n'
    fn = os.path.join(ROOT, "assets", "art", name)
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w", encoding="utf-8").write(out)
    print(f"{name:22} {len(out) / 1024:6.1f} KB")


# ---------- text as outlines (so no font is needed inside an image) ----------
_fonts = {}


def text(s, x, y, size, fill, weight=800, anchor="start"):
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    if weight not in _fonts:
        _fonts[weight] = TTFont(os.path.join(ROOT, "assets", "fonts", f"red-hat-display-latin-{weight}-normal.woff2"))
    ft = _fonts[weight]
    gs, cmap, sc = ft.getGlyphSet(), ft.getBestCmap(), size / ft["head"].unitsPerEm
    adv = [gs[cmap[ord(c)]].width * sc for c in s]
    cx = x - (sum(adv) / 2 if anchor == "middle" else sum(adv) if anchor == "end" else 0)
    pen = SVGPathPen(gs, ntos=lambda v: f(v))
    for c, a in zip(s, adv):
        gs[cmap[ord(c)]].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y)))
        cx += a
    return path(pen.getCommands(), fill)


# ---------- plants ----------
def frond(cx, cy, ang, L, droop, n=15, wide=.34):
    """One coconut leaf: a drooping spine with tapering leaflets on both sides."""
    a = math.radians(ang)
    sx = math.cos(a)

    def pt(t):
        return cx + L * t * sx, cy - L * t * math.sin(a) + droop * L * t * t

    def tan(t):
        dx, dy = L * sx, -L * math.sin(a) + 2 * droop * L * t
        return math.atan2(dy, dx)

    d = ""
    for i in range(n):
        t = .1 + .9 * i / (n - 1)
        x, y = pt(t)
        th = tan(t)
        ln = L * wide * (math.sin(math.pi * (.12 + .8 * t)) ** .75) * (1 if i < n - 1 else .8)
        w = L * .021
        for side in (1, -1):
            spread = math.radians(62 - 38 * t)
            q = th + side * spread
            tx, ty = x + ln * math.cos(q), y + ln * math.sin(q) + ln * .16
            ox, oy = w * math.cos(th), w * math.sin(th)
            d += f"M{f(x - ox)} {f(y - oy)}l{f(tx - x + ox)} {f(ty - y + oy)} {f(x + ox - tx)} {f(y + oy - ty)}z"
    x1, y1 = pt(.5)
    x2, y2 = pt(1)
    qx, qy = 2 * x1 - (cx + x2) / 2, 2 * y1 - (cy + y2) / 2
    return d, f"M{f(cx)} {f(cy)}Q{f(qx)} {f(qy)} {f(x2)} {f(y2)}"


def palm(x, y, h, lean, R, seed=1, dark=False, nuts=True, n=13):
    rnd = random.Random(seed)
    tx, ty = x + lean, y - h
    mx, my = x + lean * .18, y - h * .55
    w0, w1 = h * .042, h * .022
    trunk = f"M{f(x - w0)} {f(y)}Q{f(mx - w1 * 1.2)} {f(my)} {f(tx - w1)} {f(ty)}L{f(tx + w1)} {f(ty)}Q{f(mx + w1 * 1.6)} {f(my)} {f(x + w0)} {f(y)}Z"
    out = path(trunk, "#7A5236" if not dark else "#54402F")
    rings = ""
    for i in range(1, 12):
        t = i / 12
        px = (1 - t) ** 2 * x + 2 * (1 - t) * t * mx + t * t * tx
        py = (1 - t) ** 2 * y + 2 * (1 - t) * t * my + t * t * ty
        w = w0 + (w1 - w0) * t
        rings += f"M{f(px - w * .8)} {f(py + 1)}q{f(w * .8)} {f(w * .5)} {f(w * 1.6)} 0"
    out += line(rings, "#5E3D27" if not dark else "#3F3024", max(1, h * .007))
    back = [(158, .5), (22, .5), (118, .42), (64, .42)]
    front = [(178, .62), (2, .62), (140, .62), (40, .62), (92, .3), (200, .5), (-20, .5)]
    for grp, col, rib in ((back, LEAF_DD, "#174A2B"), (front, LEAF_D if not dark else "#26683A", LEAF_DD)):
        for i, (a, dr) in enumerate(grp):
            L = R * rnd.uniform(.88, 1.06)
            d, sp = frond(tx, ty, a + rnd.uniform(-7, 7), L, dr + rnd.uniform(-.05, .08), n)
            c = col if i % 2 == 0 else (LEAF if not dark and grp is front else col)
            out += path(d, c) + line(sp, rib, max(1, R * .018))
    if nuts:
        for dx, dy in ((-.09, .07), (.07, .09), (-.01, .13)):
            out += circ(tx + dx * R, ty + dy * R, R * .062, "#C98A2B")
    return out


def tulip(x, y, h, col, dark, s=1, lean=0):
    """Tulip with its foot at (x, y)."""
    tx, ty = x + lean, y - h
    b = 9 * s
    out = line(f"M{f(x)} {f(y)}Q{f(x)} {f(y - h * .6)} {f(tx)} {f(ty)}", LEAF_D, 2.6 * s)
    out += path(f"M{f(x)} {f(y)}C{f(x - 14 * s)} {f(y - h * .25)} {f(x - 13 * s)} {f(y - h * .55)} {f(x - 9 * s)} {f(y - h * .72)}C{f(x - 4 * s)} {f(y - h * .45)} {f(x - 1 * s)} {f(y - h * .25)} {f(x)} {f(y)}Z", LEAF)
    out += path(f"M{f(x)} {f(y)}C{f(x + 13 * s)} {f(y - h * .2)} {f(x + 13 * s)} {f(y - h * .42)} {f(x + 11 * s)} {f(y - h * .58)}C{f(x + 5 * s)} {f(y - h * .36)} {f(x + 1 * s)} {f(y - h * .2)} {f(x)} {f(y)}Z", LEAF_D)
    c = f"M{f(tx - b)} {f(ty - 15 * s)}C{f(tx - b * 1.25)} {f(ty - 3 * s)} {f(tx - b * .7)} {f(ty + 3 * s)} {f(tx)} {f(ty + 3 * s)}C{f(tx + b * .7)} {f(ty + 3 * s)} {f(tx + b * 1.25)} {f(ty - 3 * s)} {f(tx + b)} {f(ty - 15 * s)}L{f(tx + b * .45)} {f(ty - 9 * s)}L{f(tx)} {f(ty - 18 * s)}L{f(tx - b * .45)} {f(ty - 9 * s)}Z"
    out += path(c, col)
    out += path(f"M{f(tx)} {f(ty - 18 * s)}C{f(tx + b * .75)} {f(ty - 9 * s)} {f(tx + b * .6)} {f(ty)} {f(tx)} {f(ty + 3 * s)}C{f(tx - b * .6)} {f(ty)} {f(tx - b * .75)} {f(ty - 9 * s)} {f(tx)} {f(ty - 18 * s)}Z", dark)
    return out


TULIPS = [(MAGENTA, "#A90F5B"), (ORANGE, "#CF6A0C"), ("#F7C234", "#DB9A13"), ("#E8412F", "#B92A1B"), ("#FFFFFF", "#E3E9F6")]


# ---------- Dutch street ----------
def gable(kind, x, w, top, sh):
    """Outline points/commands from the left shoulder to the right shoulder (sh = shoulder y)."""
    c = x + w / 2
    if kind == "step":
        n = 4
        st, rise = (w / 2 - w * .11) / n, (sh - top) / (n + .0)
        d = f"L{f(x)} {f(sh)}"
        for i in range(n):
            d += f"L{f(x + st * i)} {f(sh - rise * (i + 1))}L{f(x + st * (i + 1))} {f(sh - rise * (i + 1))}"
        d += f"L{f(c - w * .11)} {f(top)}L{f(c + w * .11)} {f(top)}"
        for i in reversed(range(n)):
            d += f"L{f(x + w - st * (i + 1))} {f(sh - rise * (i + 1))}L{f(x + w - st * i)} {f(sh - rise * (i + 1))}"
        return d + f"L{f(x + w)} {f(sh)}"
    if kind == "bell":
        n = w * .17
        h = sh - top
        return (f"L{f(x)} {f(sh)}C{f(x + w * .06)} {f(sh - h * .1)} {f(c - n * 1.25)} {f(sh - h * .3)} {f(c - n)} {f(top + h * .24)}"
                f"Q{f(c - n * .9)} {f(top)} {f(c)} {f(top)}Q{f(c + n * .9)} {f(top)} {f(c + n)} {f(top + h * .24)}"
                f"C{f(c + n * 1.25)} {f(sh - h * .3)} {f(x + w - w * .06)} {f(sh - h * .1)} {f(x + w)} {f(sh)}")
    if kind == "neck":
        n = w * .24
        h = sh - top
        return (f"L{f(x)} {f(sh)}C{f(x + w * .02)} {f(sh - h * .42)} {f(c - n - w * .04)} {f(sh - h * .22)} {f(c - n)} {f(sh - h * .62)}"
                f"L{f(c - n)} {f(top + h * .22)}L{f(c)} {f(top)}L{f(c + n)} {f(top + h * .22)}L{f(c + n)} {f(sh - h * .62)}"
                f"C{f(c + n + w * .04)} {f(sh - h * .22)} {f(x + w - w * .02)} {f(sh - h * .42)} {f(x + w)} {f(sh)}")
    if kind == "flat":
        return f"L{f(x)} {f(top + 9)}L{f(x + w)} {f(top + 9)}"
    return f"L{f(x)} {f(sh)}L{f(c - w * .1)} {f(top + 8)}L{f(c - w * .1)} {f(top)}L{f(c + w * .1)} {f(top)}L{f(c + w * .1)} {f(top + 8)}L{f(x + w)} {f(sh)}"


def window(x, y, w, h, glass="#BFE0F2", frame="#fff", bar=1.6, sill=True):
    o = rect(x - 2.5, y - 2.5, w + 5, h + 5, frame, 1) + rect(x, y, w, h, glass)
    o += line(f"M{f(x + w / 2)} {f(y)}V{f(y + h)}M{f(x)} {f(y + h * .42)}H{f(x + w)}", frame, bar, stroke_linecap="butt")
    if sill:
        o += rect(x - 4.5, y + h + 2, w + 9, 3, frame)
    return o


def house(x, w, base, h, kind, col, dark, cols=2, rows=3, door=None, night=None, trim="#fff", gh=None, seed=0):
    """A canal house. h = total height, gh = gable height."""
    rnd = random.Random(seed)
    gh = gh or h * .26
    top, sh = base - h, base - h + gh
    body = f"M{f(x)} {f(base)}{gable(kind, x, w, top, sh)}L{f(x + w)} {f(base)}Z"
    o = path(body, col)
    # soft side shadow
    o += path(f"M{f(x + w * .86)} {f(base)}V{f(sh + 2)}H{f(x + w)}V{f(base)}Z", dark, opacity=".35")
    gl = gable(kind, x, w, top, sh)
    if kind == "flat":
        o += rect(x - 4, top, w + 8, 9, trim) + rect(x - 1, top + 9, w + 2, 3, dark)
    else:
        o += line("M" + gl[1:], trim, 3.2, stroke_linecap="butt")
    c = x + w / 2
    # hoist beam and loft window
    lw = w * .17
    ly = top + gh * (.5 if kind != "flat" else .3)
    glass = lambda: (rnd.choice(night) if night else "#BFE0F2")
    if kind != "flat":
        o += window(c - lw / 2, ly, lw, gh * .36, glass(), trim, 1.3, False)
        o += rect(c - 1.6, ly - 9, 3.2, 7, WOOD_D)
    # floors
    door = cols - 1 if door is None else door
    fl_top = sh + (8 if kind != "flat" else 0)
    ground = min(46, (base - fl_top) * .27)
    fh = (base - ground - fl_top) / rows
    ww = w / cols * .5
    for r in range(rows):
        for k in range(cols):
            wx = x + w * (k + .5) / cols - ww / 2
            wh = fh * (.66 if r else .7)
            o += window(wx, fl_top + r * fh + fh * .12, ww, wh, glass(), trim)
    # ground floor
    gy = base - ground
    o += rect(x, gy - 1.5, w, 3, dark, opacity=".5")
    for k in range(cols):
        wx = x + w * (k + .5) / cols - ww / 2
        if k == door:
            dc = rnd.choice([DEEP, "#1F5B36", "#7A1B2B", "#113E53"])
            o += rect(wx - 3, gy + 5, ww + 6, ground - 5, trim) + rect(wx, gy + 8, ww, ground - 8, dc)
            o += rect(wx, gy + 8, ww, 7, glass()) + circ(wx + ww - 3.5, base - ground * .42, 1.3, "#F7C234")
            o += rect(wx - 6, base - 3.5, ww + 12, 3.5, "#C9CFDB")
        else:
            o += window(wx, gy + 8, ww, ground * .56, glass(), trim)
    return o


def windmill(x, base, s=1, spin="s", ink=INK, body="#8C5230", cap=DEEP):
    """Smock mill with gallery. Sails turn through a CSS class."""
    X = lambda v: x + v * s
    Y = lambda v: base - v * s
    o = path(P([(X(-34), Y(0)), (X(-30), Y(52)), (X(30), Y(52)), (X(34), Y(0))]), BRICK)
    o += path(P([(X(6), Y(0)), (X(8), Y(52)), (X(30), Y(52)), (X(34), Y(0))]), BRICK_D, opacity=".45")
    o += rect(X(-8), Y(26), 16 * s, 26 * s, "#fff", 2) + rect(X(-6), Y(24), 12 * s, 24 * s, "#1F5B36", 1.5)
    o += path(P([(X(-27), Y(52)), (X(-16), Y(148)), (X(16), Y(148)), (X(27), Y(52))]), body)
    o += path(P([(X(5), Y(52)), (X(4), Y(148)), (X(16), Y(148)), (X(27), Y(52))]), WOOD_D, opacity=".45")
    th = "".join(f"M{f(X(-26 + i * 1.1))} {f(Y(62 + i * 10))}H{f(X(26 - i * 1.1))}" for i in range(9))
    o += line(th, WOOD_D, 1.1 * s, opacity=".5", stroke_linecap="butt")
    for wy in (84, 116):
        o += rect(X(-6), Y(wy + 14), 12 * s, 14 * s, "#fff", 1) + rect(X(-4), Y(wy + 12), 8 * s, 10 * s, "#BFE0F2")
    o += rect(X(-46), Y(56), 92 * s, 5 * s, "#fff")
    rail = "".join(f"M{f(X(v))} {f(Y(56))}V{f(Y(69))}" for v in range(-44, 46, 11)) + f"M{f(X(-45))} {f(Y(69))}H{f(X(45))}"
    o += line(rail, "#fff", 1.8 * s) + line(f"M{f(X(-44))} {f(Y(51))}L{f(X(-30))} {f(Y(36))}M{f(X(44))} {f(Y(51))}L{f(X(30))} {f(Y(36))}", "#fff", 2 * s)
    o += path(f"M{f(X(-21))} {f(Y(146))}C{f(X(-20))} {f(Y(172))} {f(X(-6))} {f(Y(180))} {f(X(4))} {f(Y(178))}C{f(X(18))} {f(Y(175))} {f(X(22))} {f(Y(160))} {f(X(21))} {f(Y(146))}Z", cap)
    hx, hy = X(0), Y(160)
    arm = ""
    for a in range(4):
        b = line(f"M{f(hx)} {f(hy)}V{f(hy - 96 * s)}", ink, 4 * s)
        b += rect(hx + 1 * s, hy - 94 * s, 17 * s, 74 * s, "#fff", 0, opacity=".85")
        lat = "".join(f"M{f(hx)} {f(hy - v * s)}h{f(18 * s)}" for v in range(20, 95, 9)) + f"M{f(hx + 9 * s)} {f(hy - 94 * s)}v{f(74 * s)}M{f(hx + 18 * s)} {f(hy - 94 * s)}v{f(74 * s)}"
        b += line(lat, ink, 1.4 * s, stroke_linecap="butt")
        arm += g(b, transform=f"rotate({a * 90} {f(hx)} {f(hy)})")
    o += f'<g class="{spin}" style="transform-origin:{f(hx)}px {f(hy)}px">{arm}</g>' + circ(hx, hy, 6 * s, ORANGE) + circ(hx, hy, 2.4 * s, "#fff")
    return o


def bicycle(x, y, s=1, col=INK, wheel=None, rim="#33405F"):
    """Dutch upright bike, rear hub at (x, y), front hub 100*s to the right."""
    X = lambda v: x + v * s
    Y = lambda v: y - v * s
    R = 33 * s
    wc = f' class="{wheel}"' if wheel else ""
    o = ""
    for hx in (0, 100):
        sp = "".join(f"M{f(X(hx))} {f(Y(0))}L{f(X(hx) + R * math.cos(t))} {f(Y(0) + R * math.sin(t))}" for t in [i * math.pi / 5 for i in range(10)])
        o += f'<g{wc} style="transform-origin:{f(X(hx))}px {f(Y(0))}px">' + line(sp, "#9AA6C2", 1.1 * s) + "</g>"
        o += circ(X(hx), Y(0), R, "none", stroke=rim, stroke_width=f(4.6 * s)) + circ(X(hx), Y(0), R - 4 * s, "none", stroke="#D5DCEB", stroke_width=f(1.4 * s))
    o += line(f"M{f(X(-37))} {f(Y(4))}A{f(37 * s)} {f(37 * s)} 0 0 1 {f(X(30))} {f(Y(22))}", col, 4 * s)
    o += line(f"M{f(X(70))} {f(Y(23))}A{f(37 * s)} {f(37 * s)} 0 0 1 {f(X(120))} {f(Y(31))}", col, 4 * s)
    o += line(f"M{f(X(0))} {f(Y(0))}L{f(X(40))} {f(Y(2))}L{f(X(28))} {f(Y(54))}L{f(X(0))} {f(Y(0))}M{f(X(40))} {f(Y(2))}Q{f(X(66))} {f(Y(24))} {f(X(82))} {f(Y(58))}M{f(X(33))} {f(Y(26))}Q{f(X(60))} {f(Y(36))} {f(X(84))} {f(Y(66))}", col, 5 * s)
    o += line(f"M{f(X(100))} {f(Y(0))}Q{f(X(92))} {f(Y(20))} {f(X(80))} {f(Y(78))}", col, 5 * s)
    o += line(f"M{f(X(80))} {f(Y(78))}Q{f(X(78))} {f(Y(90))} {f(X(66))} {f(Y(88))}L{f(X(56))} {f(Y(84))}", rim, 4 * s)
    o += path(f"M{f(X(12))} {f(Y(60))}Q{f(X(28))} {f(Y(70))} {f(X(44))} {f(Y(59))}Q{f(X(30))} {f(Y(54))} {f(X(12))} {f(Y(60))}Z", WOOD_D)
    o += circ(X(40), Y(2), 7 * s, rim) + circ(X(40), Y(2), 3 * s, "#fff")
    o += path(P([(X(4), Y(2)), (X(40), Y(8)), (X(40), Y(-3)), (X(2), Y(-3))]), col)
    o += circ(X(92), Y(62), 4.6 * s, "#F7C234")
    return o


def wave(y, amp, half, width, off=0):
    d = f"M{f(-half * 2 + off)} {f(y)}q{f(half / 2)} {f(-amp)} {f(half)} 0"
    n = int((width + half * 4) / half)
    return d + f"t{f(half)} 0" * n
