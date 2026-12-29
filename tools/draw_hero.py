"""Draws the home page scene: Kerala backwaters in the east, a Dutch canal in the west."""
from art_lib import *

CSS = """
.s{animation:spin 26s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}
.c1{animation:drift 60s ease-in-out infinite alternate}.c2{animation:drift 85s ease-in-out infinite alternate-reverse}@keyframes drift{from{transform:translateX(-40px)}to{transform:translateX(60px)}}
.bob{animation:bob 4.4s ease-in-out infinite}@keyframes bob{50%{transform:translateY(3px)}}
.go{animation:go 38s ease-in-out infinite alternate}@keyframes go{from{transform:translateX(0)}to{transform:translateX(var(--far,170px))}}
.row{animation:row 2.2s ease-in-out infinite}@keyframes row{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(9deg)}}
.oar{animation:oar 2.2s ease-in-out infinite}@keyframes oar{0%,100%{transform:rotate(-13deg)}50%{transform:rotate(17deg)}}
.w1{animation:w 9s linear infinite}.w2{animation:w 13s linear infinite reverse}@keyframes w{to{transform:translateX(120px)}}
.sway{animation:sway 7s ease-in-out infinite}@keyframes sway{0%,100%{transform:rotate(-1.1deg)}50%{transform:rotate(1.3deg)}}
"""

SHIRTS = [(ORANGE, "#CF6A0C"), (GREEN, "#4F8A1C"), (SKY, "#1678AD"), (MAGENTA, "#A90F5B")]


def rowboat(x, y, s=1):
    """Snake boat with the four rowers from the logo. (x, y) = waterline at the stern."""
    X = lambda v: x + v * s
    Y = lambda v: y - v * s
    o = ""
    seats = [92, 146, 200, 254]
    for i, sx in enumerate(seats):
        c, d = SHIRTS[i]
        px, py = X(sx), Y(16)
        b = path(f"M{f(X(sx - 13))} {f(Y(12))}C{f(X(sx - 14))} {f(Y(32))} {f(X(sx - 9))} {f(Y(48))} {f(X(sx + 1))} {f(Y(52))}C{f(X(sx + 11))} {f(Y(50))} {f(X(sx + 13))} {f(Y(34))} {f(X(sx + 12))} {f(Y(12))}Z", c)
        b += path(f"M{f(X(sx - 13))} {f(Y(12))}C{f(X(sx - 14))} {f(Y(32))} {f(X(sx - 9))} {f(Y(48))} {f(X(sx + 1))} {f(Y(52))}C{f(X(sx - 4))} {f(Y(38))} {f(X(sx - 5))} {f(Y(24))} {f(X(sx - 4))} {f(Y(12))}Z", d)
        b += rect(X(sx - 1), Y(58), 7 * s, 9 * s, SKIN_D)
        b += circ(X(sx + 4), Y(66), 10.5 * s, SKIN)
        b += path(f"M{f(X(sx - 8))} {f(Y(62))}C{f(X(sx - 10))} {f(Y(82))} {f(X(sx + 12))} {f(Y(84))} {f(X(sx + 14))} {f(Y(70))}C{f(X(sx + 6))} {f(Y(73))} {f(X(sx + 1))} {f(Y(72))} {f(X(sx - 1))} {f(Y(66))}C{f(X(sx - 2))} {f(Y(62))} {f(X(sx - 5))} {f(Y(60))} {f(X(sx - 8))} {f(Y(62))}Z", HAIR)
        if i in (1, 3):
            b += circ(X(sx - 9), Y(68), 6 * s, HAIR)
        b += line(f"M{f(X(sx + 3))} {f(Y(43))}Q{f(X(sx + 14))} {f(Y(28))} {f(X(sx + 27))} {f(Y(32))}", d, 7.5 * s)
        b += circ(X(sx + 28), Y(32), 4.4 * s, SKIN)
        o += f'<g class="row" style="transform-origin:{f(px)}px {f(py)}px;animation-delay:{-.07 * i:.2f}s">{b}</g>'
    hull = (f"M{f(X(0))} {f(Y(58))}C{f(X(14))} {f(Y(30))} {f(X(34))} {f(Y(18))} {f(X(70))} {f(Y(16))}L{f(X(296))} {f(Y(14))}"
            f"C{f(X(330))} {f(Y(14))} {f(X(352))} {f(Y(20))} {f(X(372))} {f(Y(34))}C{f(X(352))} {f(Y(2))} {f(X(322))} {f(Y(-9))} {f(X(290))} {f(Y(-10))}"
            f"L{f(X(70))} {f(Y(-10))}C{f(X(30))} {f(Y(-10))} {f(X(10))} {f(Y(14))} {f(X(0))} {f(Y(58))}Z")
    o += path(hull, "#4A2A1A")
    o += line(f"M{f(X(3))} {f(Y(50))}C{f(X(16))} {f(Y(24))} {f(X(36))} {f(Y(12))} {f(X(72))} {f(Y(10))}L{f(X(296))} {f(Y(8))}C{f(X(326))} {f(Y(8))} {f(X(346))} {f(Y(14))} {f(X(360))} {f(Y(22))}", "#F7C234", 2.6 * s)
    for k in range(5):
        o += circ(X(6 + k * 5.2), Y(40 - k * 6.2), 2.2 * s, "#F7C234")
    for i, sx in enumerate(seats):
        px, py = X(sx + 27), Y(31)
        ox, oy = X(sx - 8), Y(-24)
        o += (f'<g class="oar" style="transform-origin:{f(X(sx + 12))}px {f(Y(12))}px;animation-delay:{-.07 * i:.2f}s">' +
              line(f"M{f(px)} {f(py)}L{f(ox)} {f(oy)}", "#E9C58F", 3.4 * s) +
              path(f"M{f(ox + 5 * s)} {f(oy - 9 * s)}L{f(ox - 9 * s)} {f(oy + 14 * s)}Q{f(ox - 16 * s)} {f(oy + 14 * s)} {f(ox - 14 * s)} {f(oy + 6 * s)}Z", "#E9C58F") + "</g>")
    return o


def houseboat(x, y, s=1):
    """Kettuvallam: a rice boat with a woven cane roof."""
    X = lambda v: x + v * s
    Y = lambda v: y - v * s
    o = ""
    roof = (f"M{f(X(44))} {f(Y(16))}V{f(Y(56))}C{f(X(50))} {f(Y(92))} {f(X(100))} {f(Y(92))} {f(X(108))} {f(Y(70))}"
            f"C{f(X(118))} {f(Y(104))} {f(X(180))} {f(Y(104))} {f(X(190))} {f(Y(70))}C{f(X(200))} {f(Y(92))} {f(X(246))} {f(Y(90))} {f(X(252))} {f(Y(56))}V{f(Y(16))}Z")
    o += path(roof, "#D9A354")
    cid = f"hb{int(x)}"
    o += f'<clipPath id="{cid}"><path d="{roof}"/></clipPath>'
    wv = "".join(f"M{f(X(30 + i * 13))} {f(Y(10))}l{f(60 * s)} {f(-100 * s)}M{f(X(-20 + i * 13))} {f(Y(110))}l{f(60 * s)} {f(100 * s)}" for i in range(22))
    o += g(line(wv, "#B97F35", 1.4 * s, opacity=".6") + rect(X(40), Y(26), 220 * s, 12 * s, "#B97F35", opacity=".45"), clip_path=f"url(#{cid})")
    for a, w, h in ((58, 40, 34), (122, 54, 42), (200, 40, 34)):
        o += path(f"M{f(X(a))} {f(Y(18))}V{f(Y(18 + h * .5))}Q{f(X(a + w / 2))} {f(Y(18 + h * 1.35))} {f(X(a + w))} {f(Y(18 + h * .5))}V{f(Y(18))}Z", "#4A2A1A")
        o += path(f"M{f(X(a + 4))} {f(Y(18))}V{f(Y(18 + h * .46))}Q{f(X(a + w / 2))} {f(Y(18 + h * 1.2))} {f(X(a + w - 4))} {f(Y(18 + h * .46))}V{f(Y(18))}Z", "#FFE3AE")
        o += line(f"M{f(X(a + w / 2))} {f(Y(18))}V{f(Y(18 + h * .82))}", "#4A2A1A", 2 * s, stroke_linecap="butt")
    o += line(f"M{f(X(14))} {f(Y(18))}V{f(Y(50))}H{f(X(46))}", "#4A2A1A", 2.6 * s) + path(f"M{f(X(6))} {f(Y(50))}Q{f(X(28))} {f(Y(64))} {f(X(50))} {f(Y(54))}L{f(X(48))} {f(Y(48))}Z", "#D9A354")
    o += path(f"M{f(X(-34))} {f(Y(44))}C{f(X(-22))} {f(Y(24))} {f(X(-4))} {f(Y(19))} {f(X(24))} {f(Y(18))}H{f(X(262))}C{f(X(284))} {f(Y(19))} {f(X(302))} {f(Y(26))} {f(X(314))} {f(Y(44))}C{f(X(304))} {f(Y(6))} {f(X(284))} {f(Y(-8))} {f(X(256))} {f(Y(-8))}H{f(X(26))}C{f(X(-4))} {f(Y(-8))} {f(X(-24))} {f(Y(6))} {f(X(-34))} {f(Y(44))}Z", "#5B3420")
    o += line(f"M{f(X(-18))} {f(Y(22))}C{f(X(-6))} {f(Y(13))} {f(X(10))} {f(Y(11))} {f(X(26))} {f(Y(11))}H{f(X(258))}C{f(X(276))} {f(Y(12))} {f(X(290))} {f(Y(16))} {f(X(300))} {f(Y(24))}", "#E9B65F", 2.2 * s)
    return o


def cloud(x, y, s, cls, op=".9"):
    d = f"M{f(x)} {f(y)}a{f(20*s)} {f(20*s)} 0 0 1 {f(8*s)} {f(-38*s)}a{f(34*s)} {f(34*s)} 0 0 1 {f(62*s)} {f(-14*s)}a{f(26*s)} {f(26*s)} 0 0 1 {f(46*s)} {f(16*s)}a{f(18*s)} {f(18*s)} 0 0 1 {f(8*s)} {f(36*s)}Z"
    return path(d, "#fff", class_=cls, opacity=op)


def birds(x, y, s=1):
    return line("".join(f"M{f(x+a*s)} {f(y+b*s)}q{f(5*s)} {f(-6*s)} {f(9*s)} 0q{f(4*s)} {f(-6*s)} {f(9*s)} 0" for a, b in ((0, 0), (30, -12), (44, 8), (68, -4))), INK, 1.8 * s, opacity=".55")


def tuft(x, y, s, col=LEAF_D):
    return path(f"M{f(x)} {f(y)}q{f(-14*s)} {f(-10*s)} {f(-18*s)} {f(-26*s)}q{f(12*s)} {f(6*s)} {f(16*s)} {f(16*s)}q{f(-2*s)} {f(-16*s)} {f(4*s)} {f(-28*s)}q{f(8*s)} {f(12*s)} {f(6*s)} {f(28*s)}q{f(6*s)} {f(-12*s)} {f(18*s)} {f(-15*s)}q{f(-4*s)} {f(16*s)} {f(-20*s)} {f(25*s)}Z", col)


def tulip_row(x0, x1, y, seed, step=15, h=(26, 40), s=.8):
    r = random.Random(seed)
    o, x, k = "", x0, 0
    while x < x1:
        c, d = TULIPS[(k // 3) % 5]
        o += tulip(x, y + r.uniform(-2, 3), r.uniform(*h), c, d, s, r.uniform(-3, 3))
        x += step * r.uniform(.8, 1.2)
        k += 1
    return o


def quay(x0, x1, y):
    o = rect(x0, y, x1 - x0, 26, "#8D4A3B") + rect(x0, y - 6, x1 - x0, 9, "#E7E0D6") + rect(x0, y + 3, x1 - x0, 3, "#6E3629")
    d = ""
    for r in range(3):
        yy = y + 11 + r * 7
        d += f"M{f(x0)} {f(yy)}H{f(x1)}"
        xx = x0 + (9 if r % 2 else 0)
        while xx < x1:
            d += f"M{f(xx)} {f(yy - 6)}v6"
            xx += 18
    return o + line(d, "#6E3629", 1, opacity=".6", stroke_linecap="butt")


def lamp(x, y, s=1):
    X = lambda v: x + v * s
    Y = lambda v: y - v * s
    return line(f"M{f(X(0))} {f(Y(0))}V{f(Y(86))}", DEEP, 3.6 * s) + rect(X(-5), Y(8), 10 * s, 8 * s, DEEP, 2) + path(P([(X(-7), Y(104)), (X(7), Y(104)), (X(5), Y(87)), (X(-5), Y(87))]), "#FFE9B0") + path(P([(X(-10), Y(104)), (X(10), Y(104)), (X(0), Y(113))]), DEEP)


def water(W, H, y, sunx=None, refl=()):
    o = f'<rect x="0" y="{f(y)}" width="{f(W)}" height="{f(H - y)}" fill="url(#wat)"/>'
    for x, w, h, c in refl:
        o += f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}" opacity=".2"/>'
    if sunx:
        for i in range(7):
            w = 120 - i * 13 + (i % 2) * 26
            o += rect(sunx - w / 2, y + 5 + i * 13, w, 4.5, "#FFE0A0", 2.2, opacity=f"{.9 - i * .09:.2f}")
    rnd = random.Random(4)
    for cls, c, n, op in (("w1", "#fff", int(W / 46), ".42"), ("w2", "#1D6FA3", int(W / 60), ".28")):
        d = ""
        for _ in range(n):
            wx, wy, L = rnd.uniform(-140, W), rnd.uniform(y + 34, H - 6), rnd.uniform(16, 46)
            d += f"M{f(wx)} {f(wy)}q{f(L/4)} -4 {f(L/2)} 0t{f(L/2)} 0"
        o += line(d, c, 2.2, class_=cls, opacity=op)
    return o


DEFS = ('<linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8CCBE8"/><stop offset="1" stop-color="#3C94C6"/></linearGradient>'
        '<radialGradient id="glow"><stop offset="0" stop-color="#FFD27A" stop-opacity=".95"/><stop offset=".45" stop-color="#FFD9A0" stop-opacity=".45"/><stop offset="1" stop-color="#FFE6C4" stop-opacity="0"/></radialGradient>')


def sway(body, x, y, delay=0):
    return f'<g class="sway" style="transform-origin:{f(x)}px {f(y)}px;animation-delay:{delay}s">{body}</g>'


def ridge(x0, x1, y, amp, col, seed, op="1"):
    r = random.Random(seed)
    d, x = f"M{f(x0)} {f(y)}", x0
    while x < x1:
        w = r.uniform(90, 170)
        d += f"Q{f(x + w / 2)} {f(y - amp * r.uniform(.7, 1.6))} {f(min(x + w, x1))} {f(y - (0 if x + w >= x1 else amp * .25))}"
        x += w
    return path(d + "Z", col, opacity=op)


def wide():
    W, H, y = 2400, 640, 530
    o = f'<circle cx="985" cy="{y}" r="330" fill="url(#glow)"/>' + circ(985, y - 14, 58, "#FFB74A")
    o += cloud(1130, 250, .8, "c1", ".9") + cloud(1800, 90, 1, "c2", ".9") + cloud(180, 130, 1.2, "c2", ".85") + cloud(2190, 150, 1, "c1", ".85")
    o += birds(1225, 205) + birds(300, 250, 1.1)
    # far shore
    o += ridge(0, 1040, y + 2, 44, "#A9CFA6", 3) + ridge(1100, 2400, y + 2, 26, "#B9D8B4", 5)
    for i, (px, h) in enumerate(((655, 62), (700, 84), (742, 70), (800, 92), (850, 74), (905, 88))):
        o += g(palm(px, y, h, (-1) ** i * 7, h * .42, i, nuts=False, n=7), opacity=".62")
    # near east bank
    bank = f"M0 {y + 34}V{y - 24}C200 {y - 44} 420 {y - 34} 560 {y - 10}C620 {y} 660 {y + 8} 700 {y + 12}C640 {y + 26} 420 {y + 40} 0 {y + 40}Z"
    tall = [(300, 330, -34, 118, 2), (418, 405, 26, 128, 7), (95, 390, 28, 130, 4), (548, 300, -30, 104, 9), (205, 250, 30, 96, 11)]
    back = "".join(sway(palm(px, y + 6, h, l, R, sd, dark=True), px, y, -sd) for px, h, l, R, sd in tall[2:3] + tall[4:])
    o += back
    # small Kerala house among the palms
    hx = 330
    o += rect(hx, y - 62, 130, 62, "#FFF4DF") + path(P([(hx - 22, y - 60), (hx + 26, y - 104), (hx + 104, y - 104), (hx + 152, y - 60)]), "#B5482C") + path(P([(hx + 26, y - 104), (hx + 36, y - 118), (hx + 94, y - 118), (hx + 104, y - 104)]), "#9E3A22")
    o += line("".join(f"M{f(hx - 14 + i * 13)} {y - 62}L{f(hx + 28 + i * 6)} {y - 103}" for i in range(13)), "#8C2F1A", 1.3, opacity=".5")
    o += rect(hx + 52, y - 44, 26, 44, WOOD_D) + window(hx + 14, y - 44, 24, 24, "#6B4630", "#8A5430") + window(hx + 92, y - 44, 24, 24, "#6B4630", "#8A5430")
    o += line(f"M{hx - 10} {y - 60}V{y}M{hx + 140} {y - 60}V{y}", WOOD, 5, stroke_linecap="butt")
    o += water(W, H, y, 985, [(1190, 66, 80, "#9E3524"), (1258, 66, 70, "#D98C1F"), (1330, 424, 100, INK), (1768, 92, 90, "#9E3524"), (1866, 104, 80, "#1C6E6E"), (1976, 88, 90, "#C97F1C")])
    o += path(bank, LEAF) + path(f"M0 {y + 40}V{y - 6}C240 {y - 18} 460 {y - 8} 700 {y + 12}C640 {y + 26} 420 {y + 40} 0 {y + 40}Z", LEAF_D)
    for px, h, l, R, sd in (tall[0], tall[1], tall[3]):
        o += sway(palm(px, y + 14, h, l, R, sd), px, y, -sd)
    for tx, s in ((250, 1.1), (505, 1.2), (600, .9), (150, 1), (40, 1.2), (372, .9)):
        o += tuft(tx, y + 20, s, LEAF_DD) + tuft(tx + 22, y + 22, s * .8, LEAF)
    o += f'<g class="bob">{houseboat(690, y + 40, .84)}</g>'
    # west bank: mill, tulips, canal houses
    o += path(f"M1022 {y + 14}C1060 {y - 2} 1090 {y - 12} 1130 {y - 12}H1190V{y + 26}H1060C1040 {y + 24} 1028 {y + 20} 1022 {y + 14}Z", LEAF)
    o += windmill(1108, y - 8, .9)
    o += house(1190, 66, y, 206, "step", BRICK, BRICK_D, 2, 2, 0, seed=1)
    o += house(1258, 66, y, 246, "spout", OCHRE, "#C97F1C", 2, 3, 1, seed=2)
    x = 1768
    spec = [(92, 322, "neck", BRICK, BRICK_D, 2, 3), (104, 276, "step", TEAL, "#125E5E", 3, 3), (88, 340, "bell", OCHRE, "#C97F1C", 2, 4), (110, 300, "flat", "#7B3B5B", "#5A2741", 3, 4), (96, 350, "step", BRICK, BRICK_D, 2, 4), (120, 290, "neck", INK, DEEP, 3, 3)]
    for i, (w, h, k, c, d, cc, rr) in enumerate(spec):
        o += house(x, w, y, h, k, c, d, cc, rr, i % 2, seed=20 + i)
        x += w + 5
    o += quay(1184, 2400, y)
    o += tulip_row(1036, 1184, y + 20, 8, 12, (18, 30), .72)
    o += lamp(1762, y - 4, 1.15) + bicycle(1792, y - 24, .62, MAGENTA) + lamp(2080, y - 4, 1.15)
    o += f'<g class="go" style="--far:210px"><g class="bob">{rowboat(960, y + 78, .82)}</g></g>'
    save("hero-wide.svg", W, H, o, CSS, DEFS)


def tall():
    W, H, y = 900, 560, 450
    o = f'<circle cx="290" cy="{y - 20}" r="250" fill="url(#glow)"/>' + circ(312, y - 40, 44, "#FFB74A")
    o += cloud(500, 60, .8, "c2", ".9") + birds(270, 150, .9)
    o += ridge(0, 480, y + 2, 40, "#A9CFA6", 3) + ridge(430, 900, y + 2, 22, "#B9D8B4", 5)
    o += water(W, H, y, None, [(322, 256, 90, INK), (584, 70, 70, "#9E3524"), (658, 80, 80, "#C97F1C")])
    o += path(f"M0 {y + 30}V{y - 26}C120 {y - 34} 220 {y - 20} 340 {y - 6}V{y + 26}C240 {y + 34} 100 {y + 36} 0 {y + 36}Z", LEAF)
    for px, h, l, R, sd in ((60, 300, 20, 100, 4), (150, 250, -18, 92, 6), (302, 268, -26, 84, 9), (222, 330, 10, 104, 7)):
        o += sway(palm(px, y + 4, h, l, R, sd), px, y, -sd)
    for tx in (30, 120, 205, 262):
        o += tuft(tx, y + 8, .9, LEAF_DD)
    x = 584
    for i, (w, h, k, c, d, cc, rr) in enumerate([(72, 226, "step", BRICK, BRICK_D, 2, 2), (80, 270, "bell", OCHRE, "#C97F1C", 2, 3), (86, 240, "neck", TEAL, "#125E5E", 2, 3), (90, 280, "step", BRICK, BRICK_D, 2, 3)]):
        o += house(x, w, y, h, k, c, d, cc, rr, i % 2, seed=40 + i)
        x += w + 4
    o += quay(318, 900, y) + tulip_row(258, 318, y + 16, 3, 12, (20, 30), .7)
    o += f'<g class="go" style="--far:70px"><g class="bob">{rowboat(262, y + 78, .8)}</g></g>'
    save("hero-tall.svg", W, H, o, CSS, DEFS)


def photo_house():
    """The founder's house: her photo sits in the big window (see .jh in site.css)."""
    W, H = 430, 640
    x, w, sh, top = 8, 414, 150, 8
    body = f"M{x} {H}{gable('neck', x, w, top, sh)}L{x + w} {H}Z"
    o = path(body, INK)
    bond = ""
    for r in range(33):
        yy = 160 + r * 14.5
        bond += f"M{x} {f(yy)}H{x + w}"
        xx = x + (17 if r % 2 else 0)
        while xx < x + w:
            bond += f"M{f(xx)} {f(yy)}v14.5"
            xx += 34
    o += f'<clipPath id="b"><path d="{body}"/></clipPath>' + g(line(bond, "#2B4FA6", 1.1, stroke_linecap="butt") + rect(x + w - 26, 0, 30, H, DEEP, opacity=".35"), clip_path="url(#b)")
    o += line("M" + gable("neck", x, w, top, sh)[1:], "#fff", 7, stroke_linecap="butt")
    # scrolls at the neck, loft doors with hoist beam
    for sgn in (1, -1):
        cx = 215 + sgn * 128
        o += line(f"M{cx} 134q{-sgn * 20} -4 {-sgn * 14} -20q{sgn * 8} -12 {sgn * 16} -2q2 9 {-sgn * 6} 9", "#fff", 4)
    o += path(P([(150, 47), (215, 12), (280, 47)]), "#fff") + path(P([(168, 42), (215, 18), (262, 42)]), ORANGE) + rect(209, 45, 12, 16, WOOD_D)
    o += rect(180, 64, 70, 78, "#fff", 2) + rect(186, 70, 58, 66, "#BFE0F2") + line("M215 70V136M186 92H244", "#fff", 4, stroke_linecap="butt")
    o += path("M170 70h12v66h-12zM248 70h12v66h-12z", ORANGE) + line("M172 80h8M172 92h8M172 104h8M172 116h8M250 80h8M250 92h8M250 104h8M250 116h8", "#CF6A0C", 2)
    # window surround
    o += path("M34 546V212Q34 172 215 166Q396 172 396 212V546Z", "#fff") + rect(24, 538, 382, 13, "#fff", 2) + rect(24, 549, 382, 4, DEEP, opacity=".45")
    o += path("M205 160h20l5 22h-30z", "#fff") + path("M209 164h12l3 13h-18z", ORANGE)
    o += rect(0, 622, 430, 18, "#D9DEE8", 2) + rect(0, 622, 430, 4, "#fff", 2)
    save("house-front.svg", W, H, o)
    # flower box that overlaps the bottom of the photo
    r = random.Random(5)
    o = ""
    for i in range(40):
        lx = 12 + i * 9
        o += path(f"M{f(lx)} 60q{f(r.uniform(-12, 2))} -18 {f(r.uniform(-8, 6))} {f(-r.uniform(26, 38))}q{f(r.uniform(4, 10))} 16 6 38Z", LEAF_D if i % 2 else LEAF)
    k = 0
    xx = 18
    while xx < 356:
        c, d = TULIPS[k % 5]
        o += tulip(xx, 62, r.uniform(22, 38), c, d, .92, r.uniform(-4, 4))
        xx += r.uniform(14, 20)
        k += 1
    o += rect(2, 56, 368, 30, WOOD, 3) + rect(2, 56, 368, 7, "#A86B40", 3) + line("M8 74H364", WOOD_D, 1.4, opacity=".7") + rect(40, 84, 14, 8, WOOD_D) + rect(318, 84, 14, 8, WOOD_D)
    save("flower-box.svg", 372, 92, o)


if __name__ == "__main__":
    wide()
    tall()
    photo_house()
