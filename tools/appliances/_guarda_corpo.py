"""Shared helpers of the railing modules (guarda_corpo_*).

Not a component module: make.py skips files starting with `_`.

A railing is a straight run of `Comprimento` (an instance parameter: each
placed railing takes its own length) along X, centered on the origin, its
line on y = 0 and its base on the floor (z = 0). Posts, panels and bars
repeat along the run: a component has a fixed list of pieces, so each
module writes as many as the longest run needs (LMAX) and the pieces a
shorter run does not use shrink into a point inside a piece that is always
there (see `Grp` and `shown`).
"""

from __future__ import annotations

import math

from _banheiro import *  # noqa: F401,F403
from _banheiro import EPS, Grp
from kit import ALL, FINE, FULL, COARSE, e, p, rrect

LMAX = 6.0  # the longest run the pieces cover; a longer railing is drawn as two
L = "Comprimento"


def length_param(c) -> str:
    return c.param(L, 2.0, "Length", True)


def shown(*counts) -> str:
    """Scale of a repeated piece: 1 while every count (an integer expression) is 1 or more, EPS once one is 0 or less."""
    inner = e(counts[0]) if len(counts) == 1 else f"min({', '.join(e(n) for n in counts)})"
    return f"min(1, max({EPS}, {inner}))"


def both(k1, k2):
    """Both scales (either may be None: always shown)."""
    if k1 is None:
        return k2
    if k2 is None:
        return k1
    return f"min({k1}, {k2})"


def bays(run, post, span) -> str:
    """Number of bays between posts `post` wide, their axes at most `span` apart, along `run`."""
    return f"ceil(({p(run)} - {post})/{span})"


def max_bays(post, span) -> int:
    return math.ceil((LMAX - post) / span)


def grade(c, z0, H, mat, k=None, h=(0, 0, 0), *, pw=0.05, bw=0.02, rail=(0.06, 0.03), low=(0.02, 0.04),
          span=1.5, pitch=0.12, plate=0.12, name=""):
    """A picket railing from z0 to H: square posts on base plates, a flat top rail, a bottom rail and square bars.

    The clear gap between bars, and between a bar and a post, stays within
    11 cm (NBR 14718) for `pitch` - `bw` of 10 cm. `k` hides the whole
    railing (a type without it) into `h`.
    """
    sfx = f" {name}" if name else ""
    B = bays(L, pw, span)
    P = f"(({L} - {pw})/{B})"  # between the axes of two posts
    C = f"({P} - {pw})"  # clear width of a bay
    N = f"ceil({C}/{pitch})"  # spaces between bars in a bay
    rw, rh = rail
    lw, lh = low
    ztop = f"({p(H)} - {rh})"  # underside of the top rail
    zl = f"({p(z0)} + 0.08)"  # underside of the bottom rail
    zb = f"({zl} + {lh})"  # foot of the bars
    tp = 0.008 if plate else 0  # base plate

    def xpost(b):
        return f"(-{L}/2 + {pw / 2} + {b}*{P})"

    always = Grp(c, k, h)
    always.box(f"Corrimão{sfx}", f"-{L}/2", -rw / 2, ztop, L, rw, rh, mat, detail=ALL, in_plan=True)
    always.box(f"Travessa inferior{sfx}", f"-{L}/2 + {pw}", -lw / 2, zl, f"{L} - {2 * pw}", lw, lh, mat, detail=ALL)
    for b in range(max_bays(pw, span) + 1):
        g = Grp(c, both(k, shown(f"{B} - {b} + 1")) if b else k, h)
        x = xpost(b)
        g.box(f"Montante {b + 1}{sfx}", f"{x} - {pw / 2}", -pw / 2, f"{p(z0)} + {tp}", pw, pw, f"max(0.01, {ztop} - {p(z0)} - {tp})", mat, detail=ALL, in_plan=True)
        if plate:
            g.box(f"Chapa de base {b + 1}{sfx}", f"{x} - {plate / 2}", -plate / 2, z0, plate, plate, tp, mat, detail=ALL, in_plan=True)
            for j, (dx, dy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)), 1):
                a = plate / 2 - 0.018
                g.cyl(f"Chumbador {b + 1}.{j}{sfx}", f"{x} + {dx * a}", dy * a, f"{p(z0)} + {tp}", 0.007, 0.01, "Aço galvanizado", detail=FINE)
    jmax = math.ceil((span - pw) / pitch) - 1
    for b in range(max_bays(pw, span)):
        for j in range(1, jmax + 1):
            g = Grp(c, both(k, shown(f"{B} - {b}", f"{N} - {j}")), h)
            x = f"(-{L}/2 + {pw} + {b}*{P} + {j}*{C}/{N})"
            g.box(f"Barra {b + 1}.{j}{sfx}", f"{x} - {bw / 2}", -bw / 2, zb, bw, bw, f"max(0.01, {ztop} - {zb})", mat, detail=ALL)


def u_cap(g, name, H, slot, mat, x0=None, length=None):
    """A handrail capping the top of a glass: a rounded aluminum or steel U with the glass in its slot."""
    x0 = f"-{L}/2" if x0 is None else x0
    length = L if length is None else length
    s = slot / 2
    v0, v1 = f"{p(H)} - 0.04", f"{p(H)} - 0.008"
    pts = [(-0.021, v0), (-s, v0), (-s, v1), (s, v1), (s, v0), (0.021, v0), (0.021, f"{p(H)} - 0.012", 0.03), (-0.021, f"{p(H)} - 0.012")]
    g.profile(name, "Side", pts, x0, length, mat, detail=ALL, in_plan=True)


def glass_run(c, z0, H, k=None, h=(0, 0, 0), *, tg=0.021, profile=(0.06, 0.11), span=1.2, name=""):
    """Glass panels standing in a floor U channel from z0, capped by a U handrail at H.

    The channel takes the glass `tg` thick with a 6 mm gasket on each side;
    the panels are at most `span` wide, 4 mm apart.
    """
    sfx = f" {name}" if name else ""
    pw_, ph = profile
    s = tg / 2 + 0.006  # half the slot
    base = 0.012
    g = Grp(c, k, h)
    z = lambda v: f"{p(z0)} + {v}"  # noqa: E731
    sec = [(-pw_ / 2, z(0)), (pw_ / 2, z(0)), (pw_ / 2, z(ph)), (s, z(ph)), (s, z(base)), (-s, z(base)), (-s, z(ph)), (-pw_ / 2, z(ph))]
    g.profile(f"Perfil de piso{sfx}", "Side", sec, f"-{L}/2 + 0.003", f"{L} - 0.006", "Alumínio anodizado", detail=ALL, in_plan=True)
    for nm, x in (("esquerda", f"-{L}/2"), ("direita", f"{L}/2 - 0.003")):
        g.box(f"Tampa do perfil de piso {nm}{sfx}", x, -pw_ / 2, z0, 0.003, pw_, ph, "Plástico preto", detail=ALL)
    for nm, y in (("frontal", -s), ("posterior", tg / 2)):
        g.box(f"Gaxeta {nm}{sfx}", f"-{L}/2 + 0.003", y, z(ph - 0.02), f"{L} - 0.006", 0.006, 0.02, "Borracha", detail=FINE)
        g.box(f"Calço de travamento {nm}{sfx}", f"-{L}/2 + 0.003", y, z(base + 0.01), f"{L} - 0.006", 0.006, ph - base - 0.03, "Plástico preto", detail=FINE)
    u_cap(g, f"Corrimão{sfx}", H, tg + 0.002, "Inox escovado")
    B = f"ceil({L}/{span})"
    W = f"(({L} - 0.01 - 0.004*({B} - 1))/{B})"
    zg = z(base + 0.008)
    for b in range(math.ceil(LMAX / span)):
        gb = Grp(c, both(k, shown(f"{B} - {b}")) if b else k, h)
        x = f"(-{L}/2 + 0.005 + {b}*({W} + 0.004))"
        gb.box(f"Vidro {b + 1}{sfx}", x, -tg / 2, zg, W, tg, f"max(0.01, {p(H)} - 0.012 - {zg})", "Vidro temperado", detail=ALL, in_plan=True)
        gb.box(f"Calço de assentamento {b + 1}{sfx}", f"{x} + 0.1", -tg / 2, f"{zg} - 0.008", f"{W} - 0.2", tg, 0.008, "Borracha", detail=FINE)
