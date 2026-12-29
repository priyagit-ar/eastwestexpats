"""Draws the service scenes, step pictures, Delft tiles, Dutch street and evening skyline."""
import re

from art_lib import *
from draw_hero import CSS, DEFS, SHIRTS, cloud, birds, tuft, tulip_row, quay, lamp, rowboat, water, ridge, sway

PANTS = "#2B3557"


def head(x, y, s, hair="short", skin=SKIN, turn=1):
    """Head with its chin at (x, y). turn=1 faces right."""
    X = lambda v: x + v * s * turn
    Y = lambda v: y - v * s
    o = ""
    if hair == "long":
        o += path(f"M{f(X(-13))} {f(Y(18))}C{f(X(-20))} {f(Y(2))} {f(X(-18))} {f(Y(-16))} {f(X(-15))} {f(Y(-26))}H{f(X(2))}V{f(Y(8))}Z", HAIR)
    o += rect(min(X(-4), X(4)), Y(5), 8 * s, 11 * s, SKIN_D if skin == SKIN else skin)
    o += circ(X(0), Y(13), 13 * s, skin)
    o += path(f"M{f(X(-14))} {f(Y(8))}C{f(X(-18))} {f(Y(32))} {f(X(10))} {f(Y(36))} {f(X(14))} {f(Y(18))}C{f(X(5))} {f(Y(22))} {f(X(-2))} {f(Y(21))} {f(X(-5))} {f(Y(13))}C{f(X(-6))} {f(Y(8))} {f(X(-10))} {f(Y(5))} {f(X(-14))} {f(Y(8))}Z", HAIR)
    if hair == "bun":
        o += circ(X(-14), Y(20), 7 * s, HAIR)
    if hair == "tails":
        o += circ(X(-15), Y(13), 5.5 * s, HAIR) + circ(X(-16), Y(5), 4 * s, HAIR)
    o += circ(X(6), Y(13), 1.4 * s, HAIR) + line(f"M{f(X(3))} {f(Y(6.4))}q{f(3.2 * s * turn)} {f(2.6 * s)} {f(6 * s * turn)} {f(-.6 * s)}", "#6B2F1E", 1.5 * s)
    return o


def stand(x, y, s, shirt, dark, hair="short", pants=PANTS, turn=1, arm="down", skirt=None):
    """Standing person, feet at (x, y), about 150*s tall."""
    X = lambda v: x + v * s * turn
    Y = lambda v: y - v * s
    o = line(f"M{f(X(-6))} {f(Y(4))}V{f(Y(60))}M{f(X(7))} {f(Y(4))}V{f(Y(60))}", pants, 11 * s)
    o += line(f"M{f(X(-6))} {f(Y(2))}h{f(7*s*turn)}M{f(X(7))} {f(Y(2))}h{f(7*s*turn)}", "#fff", 5 * s) + line(f"M{f(X(-6))} {f(Y(1))}h{f(7*s*turn)}M{f(X(7))} {f(Y(1))}h{f(7*s*turn)}", WOOD_D, 5 * s)
    if skirt:
        o += path(f"M{f(X(-14))} {f(Y(66))}L{f(X(-21))} {f(Y(22))}H{f(X(21))}L{f(X(14))} {f(Y(66))}Z", skirt)
    o += path(f"M{f(X(-17))} {f(Y(52))}L{f(X(-17))} {f(Y(94))}C{f(X(-16))} {f(Y(108))} {f(X(-8))} {f(Y(111))} {f(X(0))} {f(Y(111))}C{f(X(8))} {f(Y(111))} {f(X(16))} {f(Y(108))} {f(X(17))} {f(Y(94))}L{f(X(17))} {f(Y(52))}Z", shirt)
    o += head(X(0), Y(114), s, hair, turn=turn)
    sh = f"M{f(X(11))} {f(Y(99))}"
    d = {"down": f"Q{f(X(19))} {f(Y(80))} {f(X(17))} {f(Y(62))}", "wave": f"Q{f(X(30))} {f(Y(92))} {f(X(35))} {f(Y(120))}", "hold": f"Q{f(X(18))} {f(Y(78))} {f(X(36))} {f(Y(84))}"}[arm]
    end = {"down": (17, 58), "wave": (35, 125), "hold": (40, 85)}[arm]
    o += line(sh + d, dark, 9 * s) + circ(X(end[0]), Y(end[1]), 5.4 * s, SKIN)
    return o


def tree(x, y, s, c=LEAF, d=LEAF_D):
    return rect(x - 4 * s, y - 62 * s, 8 * s, 62 * s, WOOD) + ell(x, y - 92 * s, 34 * s, 44 * s, c) + path(f"M{f(x+2*s)} {f(y-135*s)}C{f(x+44*s)} {f(y-130*s)} {f(x+44*s)} {f(y-52*s)} {f(x+2*s)} {f(y-48*s)}C{f(x+22*s)} {f(y-70*s)} {f(x+22*s)} {f(y-112*s)} {f(x+2*s)} {f(y-135*s)}Z", d, opacity=".55")


def pot(x, y, s, c=ORANGE):
    o = "".join(path(f"M{f(x)} {f(y-26*s)}q{f(a*s)} {f(-18*s)} {f(a*1.5*s)} {f(-b*s)}q{f(-a*.1*s)} {f(b*.7*s)} {f(-a*1.5*s)} {f(b*s)}Z", LEAF_D if i % 2 else LEAF) for i, (a, b) in enumerate(((-22, 34), (22, 36), (-10, 52), (11, 56), (-28, 18), (27, 20))))
    return o + path(P([(x - 17 * s, y - 28 * s), (x + 17 * s, y - 28 * s), (x + 12 * s, y), (x - 12 * s, y)]), c) + rect(x - 19 * s, y - 32 * s, 38 * s, 8 * s, c, 2) + rect(x - 17 * s, y - 24 * s, 34 * s, 3 * s, "#000", opacity=".12")


def family():
    W, H, y = 560, 220, 190
    o = rect(0, 0, W, H, "#FBDCEA") + circ(430, 62, 32, "#fff", opacity=".75")
    o += g(tree(48, y, 1.05, "#F2A9C9", "#E07FAE") + tree(505, y, 1.2, "#F2A9C9", "#E07FAE") + tree(130, y, .8, "#F6C0D8", "#E99BC0"))
    o += rect(0, y, W, 30, "#8FC466") + rect(0, y + 8, W, 22, "#C4472F") + line("M0 209H560", "#fff", 3, stroke_dasharray="26 18", stroke_linecap="butt")
    # cargo bike
    bx, by = 178, 176
    o += bicycle(bx, by, .84, DEEP)
    o += line(f"M{bx+68} {by-49}Q{bx+110} {by-16} {bx+214} {by}", DEEP, 5) + circ(bx + 214, by, 22, "none", stroke="#33405F", stroke_width="4.6") + circ(bx + 214, by, 4, "#33405F")
    o += line("".join(f"M{bx+214} {by}L{f(bx+214+20*math.cos(i*math.pi/4))} {f(by+20*math.sin(i*math.pi/4))}" for i in range(8)), "#9AA6C2", 1.1)
    kx = bx + 122
    o += head(kx + 6, by - 72, .82, "tails") + path(f"M{kx-10} {by-40}q0 -30 16 -32q16 2 16 32Z", ORANGE)
    o += head(kx + 50, by - 68, .8, "short") + path(f"M{kx+34} {by-40}q0 -26 16 -28q16 2 16 28Z", SKY)
    o += line(f"M{kx+62} {by-58}Q{kx+76} {by-72} {kx+80} {by-90}", "#1678AD", 6.5) + circ(kx + 81, by - 93, 4.4, SKIN)
    o += path(P([(kx - 22, by - 48), (kx + 84, by - 48), (kx + 72, by - 6), (kx - 12, by - 6)]), "#B97A46") + rect(kx - 25, by - 52, 112, 7, WOOD, 3) + line(f"M{kx-18} {by-32}H{kx+80}M{kx-15} {by-19}H{kx+76}", WOOD, 1.6)
    # parent
    hx, hy = bx + 24, by - 52
    o += line(f"M{hx+2} {hy}Q{hx+34} {hy+2} {hx+26} {hy+28}L{hx+18} {hy+50}", PANTS, 12) + line(f"M{hx+15} {hy+53}h12", WOOD_D, 6)
    o += path(f"M{hx-14} {hy+10}C{hx-18} {hy-22} {hx-6} {hy-50} {hx+8} {hy-52}C{hx+24} {hy-50} {hx+22} {hy-20} {hx+20} {hy+8}Z", MAGENTA)
    o += path(f"M{hx-14} {hy+10}C{hx-18} {hy-22} {hx-6} {hy-50} {hx+8} {hy-52}C{hx} {hy-34} {hx-4} {hy-12} {hx-2} {hy+9}Z", "#A90F5B")
    o += head(hx + 12, hy - 54, .98, "bun")
    o += line(f"M{hx+14} {hy-40}Q{hx+22} {hy-20} {hx+40} {hy-20}", "#A90F5B", 8.5) + circ(hx + 42, hy - 20, 4.8, SKIN)
    o += tulip_row(10, 150, y + 6, 4, 13, (16, 24), .62) + tulip_row(430, 555, y + 6, 9, 13, (16, 24), .62)
    save("svc-family.svg", W, H, o, par="xMidYMax slice")


def suitcase(x, y, w, h, c, d, stick=()):
    o = line(f"M{x+w*.36} {y-h}v-12h{w*.28}v12", "#33405F", 4) + rect(x, y - h, w, h, c, 8) + rect(x + w * .12, y - h, 7, h, d) + rect(x + w * .88 - 7, y - h, 7, h, d)
    for sx, sy, sc, t in stick:
        o += circ(x + sx, y - sy, 10, sc) if not t else rect(x + sx - 12, y - sy - 8, 24, 16, sc, 2)
    return o + circ(x + 12, y + 2, 4, "#33405F") + circ(x + w - 12, y + 2, 4, "#33405F")


def settle():
    W, H, y = 560, 220, 194
    o = rect(0, 0, W, H, "#CDE9F7")
    o += rect(262, 0, 298, y, "#C4472F")
    d = ""
    for r in range(14):
        d += f"M262 {8 + r * 14}H560" + "".join(f"M{262 + 15 + i * 30 + (15 if r % 2 else 0)} {8 + r * 14}v14" for i in range(10))
    o += line(d, "#9E3524", 1.1, opacity=".6", stroke_linecap="butt")
    o += rect(262, 0, 7, y, "#9E3524")
    # door
    o += rect(322, 18, 96, y - 18, "#fff") + rect(330, 26, 80, 26, "#BFE0F2") + line("M350 26V52M370 26V52M390 26V52", "#fff", 3) + rect(330, 58, 80, y - 58, "#1F5B36") + rect(340, 70, 26, 44, "#2F7A3A") + rect(374, 70, 26, 44, "#2F7A3A") + rect(340, 126, 26, 54, "#2F7A3A") + rect(374, 126, 26, 54, "#2F7A3A") + circ(370, 122, 3.6, "#F7C234") + rect(355, 116, 30, 4, "#F7C234", 1)
    o += rect(436, 62, 28, 28, INK, 3) + text("17", 450, 82, 17, "#fff", 800, "middle")
    o += rect(486, 50, 64, 82, "#fff") + rect(492, 56, 52, 70, "#FFE3AE") + line("M518 56V126M492 84H544", "#fff", 4) + rect(480, 130, 76, 6, "#fff")
    o += rect(0, y, W, 26, "#DCE3EC") + rect(310, y - 7, 120, 9, "#EDF0F5") + rect(326, y - 4, 88, 9, "#8A5430", 2) + text("welkom", 370, y + 3.2, 8.4, "#FFE9B0", 800, "middle")
    o += pot(448, y, 1.05) + pot(302, y, .9, SKY)
    # arriving
    o += suitcase(66, y - 4, 72, 92, ORANGE, "#CF6A0C", ((24, 62, "#fff", 0), (46, 34, "#F7C234", 1))) + suitcase(24, y - 4, 52, 60, MAGENTA, "#A90F5B", ((26, 30, "#fff", 1),))
    o += stand(168, y + 1, 1.04, SKY, "#1678AD", "short", turn=1) + stand(222, y + 1, .96, "#F7C234", "#DB9A13", "long", turn=1, arm="wave", skirt=MAGENTA)
    # passport
    o += g(rect(0, 0, 52, 68, INK, 5) + circ(26, 28, 12, "none", stroke="#F7C234", stroke_width="2") + line("M14 28h24M26 16c-7 7 -7 17 0 24c7 -7 7 -17 0 -24", "#F7C234", 1.6) + rect(13, 50, 26, 4, "#F7C234", 1), transform="translate(12 12) scale(.92) rotate(-9 26 34)")
    o += g(rect(0, 0, 76, 40, "none", 4, stroke=MAGENTA, stroke_width="2.6") + text("visa", 38, 26, 18, MAGENTA, 800, "middle"), transform="translate(72 14) scale(.86) rotate(7 38 20)")
    save("svc-settle.svg", W, H, o, par="xMidYMax slice")


def car(x, y, s, c, d):
    X = lambda v: x + v * s
    Y = lambda v: y - v * s
    o = path(f"M{f(X(0))} {f(Y(10))}V{f(Y(34))}Q{f(X(4))} {f(Y(42))} {f(X(20))} {f(Y(44))}L{f(X(38))} {f(Y(66))}Q{f(X(42))} {f(Y(70))} {f(X(50))} {f(Y(70))}H{f(X(92))}Q{f(X(100))} {f(Y(70))} {f(X(106))} {f(Y(64))}L{f(X(124))} {f(Y(44))}Q{f(X(146))} {f(Y(42))} {f(X(148))} {f(Y(30))}V{f(Y(10))}Z", c)
    o += path(P([(X(30), Y(45)), (X(45), Y(63)), (X(70), Y(63)), (X(70), Y(45))]), "#D8EDF8") + path(P([(X(76), Y(45)), (X(76), Y(63)), (X(96), Y(63)), (X(113), Y(45))]), "#D8EDF8")
    o += rect(X(0), Y(20), 148 * s, 5 * s, d) + circ(X(143), Y(32), 4 * s, "#FFE9B0")
    for w in (32, 116):
        o += circ(X(w), Y(10), 14 * s, "#26304D") + circ(X(w), Y(10), 6 * s, "#D5DCEB")
    return o


def home():
    W, H, y = 1160, 220, 192
    o = rect(0, 0, W, H, "#FFE7C7") + circ(210, 50, 26, "#FFC56B") + cloud(620, 48, .55, "", ".9") + cloud(60, 74, .5, "", ".9")
    o += tree(30, y, .95) + tree(396, y, .85) + tree(1130, y, 1)
    x = 70
    for i, (w, h, k, c, d, cc, rr) in enumerate([(70, 150, "neck", BRICK, BRICK_D, 2, 2), (78, 168, "step", TEAL, "#125E5E", 2, 2), (72, 142, "spout", OCHRE, "#C97F1C", 2, 2)]):
        o += house(x, w, y, h, k, c, d, cc, rr, i % 2, seed=60 + i)
        x += w + 3
    x = 690
    for i, (w, h, k, c, d, cc, rr) in enumerate([(84, 174, "bell", INK, DEEP, 2, 2), (72, 150, "step", BRICK, BRICK_D, 2, 2), (90, 164, "neck", "#7B3B5B", "#5A2741", 3, 2), (74, 146, "spout", OCHRE, "#C97F1C", 2, 2), (84, 170, "step", TEAL, "#125E5E", 2, 2)]):
        o += house(x, w, y, h, k, c, d, cc, rr, i % 2, seed=70 + i)
        x += w + 3
    o += rect(0, y, W, 28, "#DCE3EC") + rect(0, y, W, 5, "#EDF0F5")
    # for sale sign and the handover of the keys
    o += line(f"M452 {y}V78", WOOD, 7, stroke_linecap="butt") + rect(410, 62, 84, 44, MAGENTA, 5) + text("Te koop", 452, 90, 18, "#fff", 800, "middle") + g(rect(-38, -9, 76, 18, "#F7C234", 3) + text("verkocht!", 0, 5, 13, DEEP, 800, "middle"), transform="translate(452 112) rotate(-7)")
    o += stand(540, y + 2, .98, INK, DEEP, "bun", arm="hold", skirt=ORANGE) + stand(650, y + 2, 1.02, GREEN, "#4F8A1C", "short", turn=-1, arm="hold")
    kx, ky = 594, y - 86
    o += circ(kx, ky + 12, 9, "none", stroke="#E0A21B", stroke_width="4.5") + line(f"M{kx} {ky+21}v24M{kx} {ky+36}h8M{kx} {ky+44}h7", "#E0A21B", 4.5) + line(f"M{kx-14} {ky-10}l-5 -8M{kx} {ky-13}v-10M{kx+14} {ky-10}l5 -8", ORANGE, 3)
    o += car(930, y + 14, .82, SKY, "#1678AD") + bicycle(300, y - 18, .54, MAGENTA)
    save("svc-home.svg", W, H, o, par="xMidYMax slice")


def work():
    W, H, y = 560, 220, 182
    o = rect(0, 0, W, H, "#DDEFC9")
    # window with a view
    o += rect(38, 20, 214, 122, "#fff", 4) + rect(46, 28, 198, 106, "#BFE3F5")
    x, v = 52, ""
    for i, (w, h, k, c, d) in enumerate([(38, 74, "step", BRICK, BRICK_D), (40, 86, "neck", OCHRE, "#C97F1C"), (36, 70, "spout", TEAL, "#125E5E"), (40, 82, "bell", INK, DEEP), (30, 66, "step", BRICK, BRICK_D)]):
        v += house(x, w, 134, h, k, c, d, 2, 1, 0, seed=80 + i)
        x += w + 1
    o += '<clipPath id="v"><rect x="46" y="28" width="198" height="106"/></clipPath>' + g(v, clip_path="url(#v)") + line("M145 28V134", "#fff", 7, stroke_linecap="butt") + rect(30, 140, 230, 8, "#fff", 2) + pot(62, 141, .62, MAGENTA)
    # shelf
    o += rect(430, 66, 108, 6, WOOD)
    bx = 436
    for w, h, c in ((10, 36, INK), (12, 42, ORANGE), (9, 32, MAGENTA), (12, 38, SKY), (10, 44, "#1F5B36"), (13, 34, "#F7C234")):
        o += rect(bx, 66 - h, w, h, c, 1)
        bx += w + 1.5
    o += pot(526, 66, .5, SKY)
    # person at the desk
    px = 350
    o += path(f"M{px-34} {y}C{px-36} 128 {px-28} 104 {px} 102C{px+28} 104 {px+36} 128 {px+34} {y}Z", GREEN) + path(f"M{px-9} 103L{px} 120L{px+9} 103Z", "#fff")
    o += head(px, 98, 1.35, "long", turn=-1)
    o += line(f"M{px-24} 122Q{px-40} 156 {px-54} 168", "#4F8A1C", 12) + circ(px - 56, 169, 6.5, SKIN)
    # laptop, letter, cup
    o += path(P([(222, 122), (300, 122), (310, y - 5), (232, y - 5)]), "#33405F") + circ(266, 148, 5, "#9AA6C2") + rect(230, y - 7, 100, 6, "#9AA6C2", 2)
    o += g(rect(0, 0, 66, 46, "#fff", 2) + line("M9 11H40M9 20H56M9 29H50", "#9AA6C2", 3) + circ(52, 35, 8, MAGENTA), transform=f"translate(404 {y-46}) rotate(4)")
    o += path(f"M498 {y-26}h26v14q0 10 -13 10t-13 -10Z", ORANGE) + line(f"M524 {y-22}q12 1 8 10q-3 5 -9 4", ORANGE, 4) + line(f"M506 {y-34}q-4 -6 0 -11t0 -11M516 {y-34}q-4 -6 0 -11t0 -11", "#fff", 2.6)
    o += rect(150, y - 1, 410, 11, WOOD, 3) + rect(150, y + 8, 410, 4, WOOD_D) + rect(172, y + 12, 12, 40, WOOD_D) + rect(526, y + 12, 12, 40, WOOD_D)
    save("svc-work.svg", W, H, o, par="xMidYMax slice")


def lotus(x, y, s, c="#F5B7D2", d="#E889B4"):
    o = ""
    for a, col, l in ((-64, d, 34), (64, d, 34), (-38, c, 40), (38, c, 40), (-16, d, 42), (16, d, 42), (0, "#FBD8E7", 44)):
        o += g(path(f"M0 0C{f(-13*s)} {f(-l*.4*s)} {f(-9*s)} {f(-l*.8*s)} 0 {f(-l*s)}C{f(9*s)} {f(-l*.8*s)} {f(13*s)} {f(-l*.4*s)} 0 0Z", col), transform=f"translate({f(x)} {f(y)}) rotate({a})")
    return o


def life():
    W, H = 560, 220
    o = f'<rect width="{W}" height="{H}" fill="url(#ev)"/>'
    for sx, sy, r in ((60, 70, 1.5), (120, 96, 1.2), (205, 80, 1.6), (330, 90, 1.3), (402, 72, 1.6), (505, 92, 1.3), (268, 104, 1.1), (452, 108, 1.2)):
        o += circ(sx, sy, r, "#fff", opacity=".8")
    # marigold garland
    r = random.Random(2)
    for (x0, x1) in ((-10, 186), (186, 374), (374, 570)):
        for i in range(17):
            t = i / 16
            x, yy = x0 + (x1 - x0) * t, 8 + 50 * 4 * t * (1 - t) * .82
            c = ("#F7A81B", "#F28C28", "#F7C234")[i % 3]
            o += circ(x, yy, 8.4, c) + circ(x, yy, 4.2, "#E0740F" if i % 3 != 2 else "#E79A12")
    for x in (186, 374):
        for i in range(5):
            o += circ(x, 12 + i * 12, 7.4, ("#F28C28", "#F7C234")[i % 2]) + circ(x, 12 + i * 12, 3.5, "#E0740F")
        o += path(f"M{x} 66l-9 16h18z", LEAF)
    o += rect(0, 142, W, 78, "#14295F") + ell(280, 148, 330, 8, "#5B6FB3", opacity=".35")
    for x, y, s in ((92, 178, 1), (196, 196, 1.15), (368, 194, 1.15), (472, 176, 1)):
        o += ell(x, y - 24 * s, 34 * s, 34 * s, "#FFD27A", opacity=".16") + ell(x, y - 22 * s, 20 * s, 22 * s, "#FFD27A", opacity=".22")
        o += path(f"M{f(x)} {f(y-40*s)}C{f(x+10*s)} {f(y-26*s)} {f(x+9*s)} {f(y-13*s)} {f(x)} {f(y-12*s)}C{f(x-9*s)} {f(y-13*s)} {f(x-10*s)} {f(y-26*s)} {f(x)} {f(y-40*s)}Z", "#F7A81B") + path(f"M{f(x)} {f(y-29*s)}C{f(x+5*s)} {f(y-22*s)} {f(x+4*s)} {f(y-14*s)} {f(x)} {f(y-13*s)}C{f(x-4*s)} {f(y-14*s)} {f(x-5*s)} {f(y-22*s)} {f(x)} {f(y-29*s)}Z", "#FFF1C4")
        o += path(f"M{f(x-24*s)} {f(y-13*s)}H{f(x+24*s)}C{f(x+20*s)} {f(y+4*s)} {f(x+10*s)} {f(y+6*s)} {f(x)} {f(y+6*s)}C{f(x-10*s)} {f(y+6*s)} {f(x-20*s)} {f(y+4*s)} {f(x-24*s)} {f(y-13*s)}Z", "#C4682F") + line(f"M{f(x-22*s)} {f(y-9*s)}H{f(x+22*s)}", "#F7C234", 2 * s)
        o += line(f"M{f(x-18*s)} {f(y+14*s)}h{f(36*s)}M{f(x-10*s)} {f(y+20*s)}h{f(20*s)}", "#F7A81B", 2, opacity=".5")
    o += ell(282, 196, 62, 9, "#2F7A3A") + ell(300, 199, 40, 6, "#1F5B36") + lotus(282, 194, 1.5)
    save("svc-life.svg", W, H, o, "", '<linearGradient id="ev" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B3F8C"/><stop offset=".68" stop-color="#8A5C9E"/></linearGradient>', par="xMidYMax slice")


def steps():
    # 1: a conversation over chai
    W, H, y = 400, 440, 350
    o = rect(0, 0, W, H, "#FFE1BC") + circ(200, 190, 150, "#FFEFD8")
    o += rect(0, y + 40, W, 60, "#F3C68E")
    o += line("M200 0V52", DEEP, 4) + path(P([(160, 86), (240, 86), (222, 50), (178, 50)]), MAGENTA) + ell(200, 87, 34, 6, "#FFE9B0")
    for x, t, c, d, h in ((92, 1, INK, DEEP, "bun"), (308, -1, GREEN, "#4F8A1C", "short")):
        o += path(f"M{x-46*t} {y+40}V{y-54}Q{x-46*t} {y-68} {x-34*t} {y-68}H{x-26*t}V{y+40}Z", WOOD_D)
        o += path(f"M{x-32} {y+30}C{x-36} {y-50} {x-24} {y-92} {x} {y-94}C{x+24} {y-92} {x+36} {y-50} {x+32} {y+30}Z", c)
        o += head(x + 3 * t, y - 98, 1.6, h, turn=t) + line(f"M{x+18*t} {y-66}Q{x+34*t} {y-22} {x+62*t} {y-12}", d, 15) + circ(x + 66 * t, y - 11, 8.5, SKIN)
    o += rect(66, y - 2, 268, 14, WOOD, 5) + rect(190, y + 10, 20, 84, WOOD_D) + ell(200, y + 94, 60, 8, WOOD_D)
    for cx in (176, 226):
        o += path(f"M{cx-13} {y-28}h26l-4 26h-18z", "#C98A2B") + rect(cx - 14, y - 31, 28, 6, "#FFF1D6", 2) + line(f"M{cx-4} {y-40}q-5 -7 0 -13t0 -13M{cx+6} {y-40}q-5 -7 0 -13t0 -13", "#fff", 3)
    o += path("M118 118h76a14 14 0 0 1 14 14v26a14 14 0 0 1 -14 14h-50l-18 18v-18h-8a14 14 0 0 1 -14 -14v-26a14 14 0 0 1 14 -14Z", "#fff") + "".join(circ(138 + i * 18, 145, 5, c) for i, c in enumerate((ORANGE, GREEN, SKY)))
    o += path("M238 98h42a12 12 0 0 1 12 12v18a12 12 0 0 1 -12 12v14l-14 -14h-28a12 12 0 0 1 -12 -12v-18a12 12 0 0 1 12 -12Z", INK) + path("M259 131c-14 -9 -12 -21 -5 -21c3 0 5 2 5 5c0 -3 2 -5 5 -5c7 0 9 12 -5 21Z", "#fff")
    save("step-talk.svg", W, H, o, par="xMidYMid slice")
    # 2: finding the way
    o = rect(0, 0, W, H, "#C9E8F7") + cloud(40, 96, .8, "", ".95") + cloud(262, 70, .7, "", ".95")
    x = -8
    for i, (w, h, k, c, d) in enumerate([(70, 176, "step", "#E08A78", "#CC7463"), (74, 200, "neck", "#F5CB86", "#E3B467"), (66, 164, "spout", "#7FBDBD", "#66A5A5"), (76, 206, "bell", "#8093C8", "#6B7FB8"), (70, 178, "step", "#E08A78", "#CC7463"), (74, 196, "neck", "#F5CB86", "#E3B467")]):
        o += house(x, w, y, h, k, c, d, 2, 2, i % 2, seed=90 + i)
        x += w + 2
    o += rect(0, y, W, 90, "#8FC466") + path(f"M130 {H}C150 {y+50} 190 {y+30} 214 {y}H262C250 {y+34} 260 {y+60} 300 {H}Z", "#E9DCC6")
    o += rect(256, 96, 12, y - 60, WOOD) + circ(262, 94, 9, ORANGE)
    for sy, t, c, side, w in ((112, "gemeente", INK, -1, 122), (150, "huisarts", MAGENTA, 1, 112), (188, "school", "#4F8A1C", -1, 96), (226, "station", "#1678AD", 1, 102)):
        if side < 0:
            pts = [(274, sy), (274 - w, sy), (274 - w - 14, sy + 15), (274 - w, sy + 30), (274, sy + 30)]
        else:
            pts = [(250, sy), (250 + w, sy), (250 + w + 14, sy + 15), (250 + w, sy + 30), (250, sy + 30)]
        o += path(P(pts), c) + text(t, sum(p[0] for p in pts[:2]) / 2 - 2 * side * -1, sy + 21, 17, "#fff", 800, "middle")
    o += stand(118, y + 40, 1.28, ORANGE, "#CF6A0C", "long", skirt=INK) + stand(186, y + 44, 1.3, SKY, "#1678AD", "short", arm="wave") + stand(62, y + 42, .84, "#F7C234", "#DB9A13", "tails", skirt=MAGENTA)
    o += tulip_row(300, 396, y + 62, 6, 15, (26, 38), .9)
    save("step-way.svg", W, H, o, par="xMidYMid slice")


# ---------- Delft tiles with motifs from both homes ----------
B1, B2, B3 = "#1F4AA0", "#6E94D6", "#C4D6F3"


def tile(name, motif):
    o = rect(0, 0, 120, 120, "#F4F8FE") + rect(1.5, 1.5, 117, 117, "none", stroke="#D5E0F2", stroke_width="3")
    c = path("M0 0H26Q22 6 14 6Q20 12 14 20Q10 12 6 14Q6 22 0 26Z", B1) + circ(20, 20, 2.6, B2)
    for a in (0, 90, 180, 270):
        o += g(c, transform=f"rotate({a} 60 60)")
    save(f"tile-{name}.svg", 120, 120, o + motif)


def L(d, w=3, c=B1, **k):
    return line(d, c, w, **k)


def tiles():
    grd = L("M26 96q8 -4 17 0t17 0t17 0t17 0", 2.4, B2)
    tile("hall", path("M28 92V56L60 34L92 56V92Z", B3) + path("M24 58L60 32L96 58L92 62L60 40L28 62Z", B1) + rect(56, 18, 8, 18, B1) + path("M64 18h13l-4 5l4 5h-13z", B2) + "".join(rect(35 + i * 14, 62, 6, 26, B1) for i in range(4)) + rect(26, 89, 68, 6, B1) + grd)
    tile("card", g(rect(26, 40, 68, 44, B3, 6, stroke=B1, stroke_width="3") + circ(43, 58, 7, B1) + path("M31 76q0 -11 12 -11t12 11Z", B1) + L("M62 54H86M62 63H80M62 72H86", 3.4), transform="rotate(-6 60 60)"))
    tile("umbrella", path("M24 60C26 36 44 26 60 26S94 36 96 60Q90 54 84 60Q78 54 72 60Q66 54 60 60Q54 54 48 60Q42 54 36 60Q30 54 24 60Z", B2) + path("M48 60C48 44 54 30 60 26C66 30 72 44 72 60Q66 54 60 60Q54 54 48 60Z", B1) + L("M60 20V88q0 9 -8 9t-8 -8", 3.6) + L("M30 74l-4 9M88 74l-4 9M80 86l-4 9", 2.6, B2))
    tile("steth", L("M42 26q-9 0 -9 10v12q0 17 16 17t16 -17v-12q0 -10 -9 -10", 4.4) + L("M49 65v10q0 18 17 18t17 -18v-6", 4.4) + circ(83, 60, 10, B3, stroke=B1, stroke_width="4") + circ(83, 60, 3.4, B1) + circ(42, 26, 3.6, B1) + circ(56, 26, 3.6, B1) + path("M82 40c-8 -5 -7 -12 -3 -12c2 0 3 1 3 3c0 -2 1 -3 3 -3c4 0 5 7 -3 12Z", B2))
    tile("tram", rect(28, 40, 64, 42, B1, 7) + rect(33, 47, 14, 16, "#F4F8FE", 2) + rect(51, 47, 18, 30, B3, 2) + rect(73, 47, 14, 16, "#F4F8FE", 2) + L("M60 47V77", 2) + rect(33, 68, 14, 4, B2) + rect(73, 68, 14, 4, B2) + circ(42, 85, 5, B1) + circ(78, 85, 5, B1) + L("M22 93H98", 2.6, B2) + L("M22 27H98", 1.8, B2) + L("M50 40l10 -12l10 12", 2.4))
    tile("phone", rect(42, 24, 36, 70, B1, 7) + rect(46, 32, 28, 52, "#F4F8FE", 2) + circ(60, 89, 2.2, "#F4F8FE") + path("M60 40c7 4 10 4 10 4c0 14 -3 22 -10 27c-7 -5 -10 -13 -10 -27c0 0 3 0 10 -4Z", B2) + L("M55 57l4 4l7 -9", 3.2) + L("M30 48q-5 12 0 24M90 48q5 12 0 24", 2.6, B2))
    w = lambda x: circ(x, 76, 15, "none", stroke=B1, stroke_width="3") + L("".join(f"M{x} 76L{f(x+14*math.cos(i*math.pi/4))} {f(76+14*math.sin(i*math.pi/4))}" for i in range(8)), 1, B2) + circ(x, 76, 2.6, B1)
    tile("bike", w(37) + w(83) + L("M37 76L56 77L50 50ZM56 77Q68 66 75 48M52 58Q66 60 76 52M83 76Q79 60 74 40q-2 -5 -10 -3", 3.2) + path("M42 48q8 -6 17 0q-8 4 -17 0Z", B1) + grd.replace("M26 96", "M26 97"))
    tile("tea", path("M34 52H78V68Q78 86 56 86T34 68Z", B1) + L("M78 57q14 0 11 12q-3 8 -14 8", 4) + ell(56, 91, 32, 4.4, B2) + L("M47 44q-6 -7 0 -13t0 -12M62 44q-6 -7 0 -13t0 -12", 3, B2) + path("M56 74c-10 -6 -9 -14 -4 -14c2 0 4 2 4 4c0 -2 2 -4 4 -4c5 0 6 8 -4 14Z", "#F4F8FE"))
    tile("siren", path("M40 78V60Q40 42 60 42T80 60V78Z", B2) + path("M60 42Q80 42 80 60V78H66V60Q66 48 60 42Z", B1) + rect(32, 78, 56, 13, B1, 3) + L("M60 32V22M38 41l-7 -7M82 41l7 -7M30 60H21M90 60H99", 3.6) + text("112", 60, 89, 11, "#F4F8FE", 800, "middle"))
    tile("book", path("M60 42Q44 30 26 36V84Q44 78 60 90Z", B3, stroke=B1, stroke_width="3", stroke_linejoin="round") + path("M60 42Q76 30 94 36V84Q76 78 60 90Z", B2, stroke=B1, stroke_width="3", stroke_linejoin="round") + text("ij", 43, 68, 24, B1, 800, "middle") + L("M69 50q8 -4 17 -3M69 60q8 -4 17 -3M69 70q8 -4 17 -3", 2.6))
    # extra motifs for the band
    tile("tulip", L("M60 96V52", 3.6) + path("M60 96C42 88 40 70 42 58C52 66 58 80 60 96Z", B2) + path("M60 96C78 90 80 76 78 66C68 72 62 82 60 96Z", B1) + path("M44 26C40 46 46 56 60 56S80 46 76 26L68 36L60 22L52 36Z", B1) + path("M60 22C72 38 70 52 60 56C50 52 48 38 60 22Z", B2))
    pd = "".join(frond(62, 46, a, 34, dr, 9)[0] for a, dr in ((176, .6), (4, .6), (138, .5), (42, .5), (90, .3)))
    tile("palm", path("M54 96Q54 70 60 46L65 46Q62 72 62 96Z", B2) + path(pd, B1) + circ(58, 49, 3.4, B2) + circ(65, 50, 3.4, B2) + grd)
    arms = "".join(g(L("M60 50V20", 2.6) + rect(61, 21, 9, 24, B3, 0, stroke=B1, stroke_width="1.4"), transform=f"rotate({a} 60 50)") for a in (22, 112, 202, 292))
    tile("mill", path("M46 94L52 50H68L74 94Z", B2) + path("M50 52Q50 40 60 40T70 52Z", B1) + rect(56, 80, 8, 14, B1) + arms + circ(60, 50, 3.4, B1) + grd)
    tile("boat", path("M22 66Q32 82 44 82H78Q92 82 98 62Q104 92 78 93H44Q24 92 22 66Z", B1) + path("M42 80V64Q44 52 54 56Q62 44 70 56Q80 52 82 64V80Z", B2) + L("M46 80L58 56M56 80L68 56M66 80L78 58M58 80L46 60M68 80L56 56M78 80L66 56", 1.3) + L("M20 100q8 -4 16 0t16 0t16 0t16 0t16 0", 2.4, B2))
    tile("elephant", path("M30 88V64Q30 40 56 40H64Q70 30 82 33Q96 37 95 54Q95 68 92 76Q90 84 96 84Q94 91 87 89Q81 86 84 74Q82 68 78 67V88H68V74H46V88Z", B1) + path("M66 42Q56 48 60 60Q68 66 76 60Q80 48 72 40Z", B2) + circ(85, 46, 2, "#F4F8FE") + path("M38 41H58L55 58H41Z", B3) + L("M42 47h13M43 53h11", 1.6) + L("M31 62q-6 6 -4 14", 2.6) + L("M26 94H98", 2.4, B2))
    tile("house", house(40, 40, 94, 70, "step", B1, B1, 2, 1, 0, trim="#C4D6F3", seed=3).replace("#BFE0F2", "#F4F8FE") + grd)
    tile("lotus", lotus(60, 80, 1.05, B2, B1).replace("#FBD8E7", B3) + L("M28 88q8 -4 16 0t16 0t16 0t16 0", 2.8, B2) + L("M40 97q5 -3 10 0t10 0t10 0t10 0", 2.4, B2))
    tile("clogs", tulip(38, 62, 24, B2, B1, .95).replace(LEAF_D, B1).replace(LEAF, B2) + g(path("M26 62Q26 50 38 52Q44 62 58 60Q78 58 92 72Q98 82 86 84H34Q24 82 26 62Z", B1) + path("M30 60Q36 54 42 62Q46 70 38 70Q30 70 30 60Z", "#F4F8FE") + L("M66 72q5 -6 10 0q-5 6 -10 0M58 74q3 -4 6 0", 2.2, "#F4F8FE")) + L("M24 92H98", 2.4, B2))
    tile("bank", rect(26, 44, 68, 42, B3, 4, stroke=B1, stroke_width="3") + rect(27, 52, 66, 9, B1) + rect(34, 69, 20, 8, B2, 2) + circ(78, 34, 15, B2, stroke=B1, stroke_width="3") + L("M84 28q-10 -4 -11 6q1 10 11 6M69 32h9M69 36.500h8", 2.4, "#F4F8FE") + L("M32 94H88", 2.4, B2))
    tile("tax", path("M34 24H76L88 36V94H34Z", B3, stroke=B1, stroke_width="3", stroke_linejoin="round") + path("M76 24V36H88Z", B1) + L("M42 40H64M42 49H70", 3, B2) + text("30%", 61, 80, 23, B1, 800, "middle"))
    names = ["tulip", "palm", "bike", "elephant", "mill", "lotus", "house", "boat", "clogs", "tea"]
    body = ""
    for i, n in enumerate(names):
        src = open(os.path.join(ROOT, "assets", "art", f"tile-{n}.svg"), encoding="utf-8").read()
        body += f'<g transform="translate({i * 120} 0)">' + src[src.index(">") + 1:src.rindex("</svg>")] + "</g>"
    save("tile-band.svg", 1200, 120, body)


# ---------- Dutch street for the quiz page, and the evening skyline ----------
def tram(x, y, s=1):
    X = lambda v: x + v * s
    Y = lambda v: y - v * s
    o = ""
    for k in (0, 214):
        o += rect(X(k), Y(104), 204 * s, 92 * s, "#fff", 12 * s) + rect(X(k), Y(46), 204 * s, 34 * s, ORANGE) + rect(X(k), Y(50), 204 * s, 5 * s, INK)
        for i, w in enumerate((30, 30, 34, 30, 30)):
            wx = 10 + sum((30, 30, 34, 30, 30)[:i]) + i * 7.5
            if i == 2:
                o += rect(X(k + wx), Y(98), w * s, 80 * s, "#33405F", 3) + rect(X(k + wx + 3), Y(95), 12.5 * s, 70 * s, "#BFE3F5", 2) + rect(X(k + wx + 18.5), Y(95), 12.5 * s, 70 * s, "#BFE3F5", 2)
            else:
                o += rect(X(k + wx), Y(97), w * s, 40 * s, "#BFE3F5", 4 * s)
                if (i + k) % 3 != 1:
                    o += circ(X(k + wx + 15), Y(72), 6.5 * s, (SKIN, "#E6B089", SKIN_D)[(i + k) % 3]) + path(f"M{f(X(k+wx+5))} {f(Y(57))}q0 {f(-10*s)} {f(10*s)} {f(-10*s)}t{f(10*s)} {f(10*s)}Z", (MAGENTA, INK, GREEN)[(i + k) % 3])
        for w in (38, 62, 142, 166):
            o += circ(X(k + w), Y(9), 9 * s, "#33405F") + circ(X(k + w), Y(9), 3.4 * s, "#9AA6C2")
    o += rect(X(203), Y(94), 12 * s, 74 * s, "#4A5678") + circ(X(410), Y(36), 4.4 * s, "#FFF1C4") + rect(X(360), Y(116), 44 * s, 13 * s, DEEP, 3) + text("5 centrum", X(382), Y(106.6), 8.2 * s, "#FFC56B", 800, "middle")
    return o + line(f"M{f(X(90))} {f(Y(104))}l{f(16*s)} {f(-22*s)}l{f(16*s)} {f(22*s)}", "#33405F", 3 * s)


def cyclist(x, y, s, c, d, hair="short"):
    o = bicycle(x, y, s, DEEP, "wh")
    hx, hy = x + 27 * s, y - 64 * s
    o += line(f"M{f(hx)} {f(hy)}Q{f(hx+36*s)} {f(hy+4*s)} {f(hx+26*s)} {f(hy+34*s)}L{f(hx+16*s)} {f(hy+60*s)}", PANTS, 13 * s) + line(f"M{f(hx+14*s)} {f(hy+64*s)}h{f(12*s)}", WOOD_D, 6 * s)
    o += path(f"M{f(hx-14*s)} {f(hy+8*s)}C{f(hx-16*s)} {f(hy-24*s)} {f(hx)} {f(hy-54*s)} {f(hx+14*s)} {f(hy-54*s)}C{f(hx+28*s)} {f(hy-50*s)} {f(hx+22*s)} {f(hy-18*s)} {f(hx+18*s)} {f(hy+8*s)}Z", c)
    o += head(hx + 18 * s, hy - 56 * s, 1.05 * s, hair) + line(f"M{f(hx+18*s)} {f(hy-42*s)}Q{f(hx+24*s)} {f(hy-22*s)} {f(hx+42*s)} {f(hy-24*s)}", d, 9.5 * s) + circ(hx + 44 * s, hy - 24 * s, 5 * s, SKIN)
    return o


STREET_CSS = """.c1{animation:drift 60s ease-in-out infinite alternate}@keyframes drift{from{transform:translateX(-40px)}to{transform:translateX(60px)}}
.wh{animation:sp 1.6s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}
.ride{animation:ride 34s linear infinite}@keyframes ride{from{transform:translateX(-1300px)}to{transform:translateX(1500px)}}
.ride2{animation:ride 27s linear infinite;animation-delay:-9s}
.tram{animation:tram 40s linear infinite}@keyframes tram{0%{transform:translateX(-1700px)}38%,52%{transform:translateX(0)}100%{transform:translateX(2300px)}}
.s{animation:sp 24s linear infinite}
@media (prefers-reduced-motion:reduce){.ride2{transform:translateX(120px)}}"""


def street():
    W, H, y = 2400, 400, 300
    o = cloud(560, 80, .9, "c1", ".95") + cloud(1560, 78, .95, "c1", ".95") + cloud(2050, 90, .9, "c1", ".95") + birds(980, 70)
    specs = [("step", BRICK, BRICK_D), ("neck", OCHRE, "#C97F1C"), ("bell", TEAL, "#125E5E"), ("flat", "#7B3B5B", "#5A2741"), ("spout", BRICK, BRICK_D), ("neck", INK, DEEP), ("step", OCHRE, "#C97F1C"), ("bell", BRICK, BRICK_D), ("flat", TEAL, "#125E5E")]
    r = random.Random(12)
    x, i = -10, 0
    while x < W:
        if 1330 < x < 1500 and i < 100:
            o += ridge(x, x + 210, y + 2, 40, "#8FC466", 4) + windmill(x + 106, y - 14, .98)
            x += 212
            i += 100
            continue
        w = r.choice((74, 82, 90, 98, 108))
        k, c, d = specs[i % 9]
        o += house(x, w, y, r.randint(176, 262), k, c, d, 3 if w > 95 else 2, 2 if w < 80 else 3, i % 2, seed=200 + i)
        x += w + 4
        i += 1
    o += rect(0, y - 2, W, 14, "#E7EBF2") + rect(0, y + 10, W, 90, "#6C7793") + rect(0, y + 10, W, 4, "#4E5876")
    o += line(f"M0 {y+30}H{W}M0 {y+38}H{W}", "#4E5876", 2.4, stroke_linecap="butt")
    o += "".join(lamp(v, y + 2, 1.1) for v in (420, 900, 1300, 1720, 2200)) + "".join(tree(v, y + 6, .8) for v in (640, 1180, 1900))
    o += line(f"M0 168H{W}", "#4E5876", 1.4)
    o += f'<g class="tram">{tram(1130, y + 38, 1.02)}</g>'
    o += rect(0, y + 58, W, 42, "#B8452F") + line(f"M0 {y+80}H{W}", "#fff", 3.4, stroke_dasharray="30 22", stroke_linecap="butt")
    o += f'<g class="ride">{cyclist(900, y + 56, .74, ORANGE, "#CF6A0C", "bun")}</g><g class="ride2">{cyclist(1440, y + 66, .8, GREEN, "#4F8A1C")}</g>'
    save("street.svg", W, H, o, STREET_CSS)


NIGHT_CSS = """.tw{animation:tw 5s ease-in-out infinite}@keyframes tw{50%{opacity:.25}}.s{animation:sp 30s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}
.bob{animation:bob 5s ease-in-out infinite}@keyframes bob{50%{transform:translateY(3px)}}.go{animation:go 60s ease-in-out infinite alternate}@keyframes go{from{transform:translateX(-260px)}to{transform:translateX(260px)}}
.rf{animation:rf 6s ease-in-out infinite}@keyframes rf{50%{opacity:.35}}"""


def night():
    W, H, y = 2400, 330, 236
    r = random.Random(8)
    o = ""
    for i in range(60):
        o += circ(r.uniform(0, W), r.uniform(4, 120), r.uniform(.8, 1.9), "#fff", opacity=f"{r.uniform(.4,.95):.2f}", **({"class_": "tw", "style": f"animation-delay:-{r.uniform(0,5):.1f}s"} if i % 4 == 0 else {}))
    o += circ(1614, 50, 27, "#FFF1C4") + circ(1603, 43, 23, "#1E3F8F")
    cols = [("#24489C", "#1B3882"), ("#2C54AE", "#21448F"), ("#1B3882", "#152E6E"), ("#345FBB", "#294F9F")]
    kinds = ["step", "neck", "bell", "spout", "flat"]
    glow = ["#FFD27A", "#FFC45C", "#FFE3A6", "#1B3478", "#1B3478", "#FFD27A"]
    x, i, refl = -10, 0, ""
    while x < W:
        if 760 < x < 860 and i < 100:
            o += windmill(x + 92, y, .8, "s", "#8FA8E0", "#1B3882", "#152E6E").replace(BRICK, "#24489C").replace(BRICK_D, "#152E6E").replace("#BFE0F2", "#FFD27A").replace(f'fill="#fff" opacity=".85"', 'fill="#5C7CC9" opacity=".6"').replace('"#fff"', '"#5C7CC9"').replace("#5F3820", "#152E6E").replace("#F28C28", "#8FA8E0")
            x += 186
            i += 100
            continue
        w, h = r.choice((62, 70, 78, 88)), r.randint(126, 200)
        c, d = cols[i % 4]
        o += house(x, w, y, h, kinds[(i * 3) % 5], c, d, 2 if w < 80 else 3, 2 if h < 165 else 3, i % 2, night=glow, trim="#5C7CC9", seed=300 + i)
        for _ in range(2):
            refl += rect(x + r.uniform(8, w - 14), y + r.uniform(18, 60), r.uniform(6, 22), 3, "#FFD27A", 1.5, opacity=f"{r.uniform(.25,.6):.2f}")
        x += w + 3
        i += 1
    o += rect(0, y, W, 8, "#0F2150") + f'<rect y="{y+8}" width="{W}" height="{H-y-8}" fill="url(#nw)"/>' + g(refl, class_="rf")
    o += ""
    o += f'<g class="go"><g class="bob">{rowboat(1100, y + 62, .56).replace(" class=\"row\"", "").replace(" class=\"oar\"", "")}' + circ(1100 + 208, y + 44, 26, "#FFD27A", opacity=".25") + circ(1100 + 208, y + 44, 5, "#FFE9B0") + "</g></g>"
    save("skyline-night.svg", W, H, o, NIGHT_CSS, '<linearGradient id="nw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B3882"/><stop offset="1" stop-color="#14295F"/></linearGradient>')


def bits():
    """Small loose pieces used by the page itself."""
    b = re.sub(r' (class|style)="[^"]*"', "", rowboat(4, 72, .8))
    save("boat.svg", 306, 94, b)
    save("wave.svg", 80, 16, line("M-20 8q10 -9 20 0t20 0t20 0t20 0t20 0t20 0", SKY, 3.4))


if __name__ == "__main__":
    bits(); family(); settle(); home(); work(); life(); steps(); tiles(); street(); night()
