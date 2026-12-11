"""Guarda-corpo de cabos de aço ou tubos horizontais: montantes de inox, corrimão de madeira, cabos tensionados por terminais."""

from _guarda_corpo import *

INOX, WOOD = "Inox escovado", "Madeira escura"
PW = 0.04  # square posts
SPAN = 1.2
NMAX = 14  # most lines a type may have


def build():
    c = Component("Guarda-corpo de cabos de aço", "railings", "guarda-corpo-cabos", "Generic")
    length_param(c)
    H = c.param("Altura", 1.1)
    F = c.param("Fios", 10, "Number")
    D = c.param("Diametro", 0.004)
    note = "; elementos horizontais podem ser escalados: confira a NBR 14718 onde houver crianças; trechos de até 6 m"
    c.type("Cabos de aço 1,10 m",
           "Montantes de inox 40x40 mm a cada 1,2 m no máximo, 10 cabos de aço inox Ø 4 mm tensionados por terminais rosqueados, "
           "corrimão de madeira 90x35 mm" + note, Altura=1.1, Fios=10, Diametro=0.004)
    c.type("Tubos horizontais 1,10 m",
           "Montantes de inox 40x40 mm a cada 1,2 m no máximo, 9 tubos de inox Ø 16 mm passantes, corrimão de madeira 90x35 mm" + note,
           Altura=1.1, Fios=9, Diametro=0.016)

    B = bays(L, PW, SPAN)
    P = f"(({L} - {PW})/{B})"
    h = (f"-{L}/2 + {PW / 2}", 0, f"{p(H)}/2")  # inside the first post
    ztop = f"({p(H)} - 0.035)"  # underside of the handrail
    zb, zt = 0.1, f"({ztop} - 0.06)"  # the lowest and the highest line
    r = f"({D}/2)"

    c.profile("Corrimão", "Side", rrect(-0.045, ztop, 0.045, H, 0.008), f"-{L}/2", L, WOOD, detail=ALL, in_plan=True)
    for b in range(max_bays(PW, SPAN) + 1):
        g = Grp(c, shown(f"{B} - {b} + 1") if b else None, h)
        x = f"(-{L}/2 + {PW / 2} + {b}*{P})"
        g.box(f"Montante {b + 1}", f"{x} - {PW / 2}", -PW / 2, 0.006, PW, PW, f"{ztop} - 0.006", INOX, detail=ALL, in_plan=True)
        g.box(f"Chapa de base {b + 1}", f"{x} - 0.05", -0.05, 0, 0.1, 0.1, 0.006, INOX, detail=ALL, in_plan=True)
        for j, (dx, dy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)), 1):
            g.cyl(f"Parafuso da base {b + 1}.{j}", f"{x} + {dx * 0.035}", dy * 0.035, 0.006, 0.0055, 0.004, INOX, detail=FINE)

    xa, xb = f"-{L}/2 + {PW}", f"{L}/2 - {PW}"  # inner faces of the end posts
    for i in range(1, NMAX + 1):
        g = Grp(c, shown(f"{F} - {i} + 1") if i > 2 else None, h)
        z = f"({zb} + {i - 1}*({zt} - {zb})/({F} - 1))"
        g.cyl_x(f"Fio {i}", 0, z, f"{xa} + 0.06", r, f"{L} - {2 * PW} - 0.12", INOX, detail=ALL)
        for nm, x0 in (("esquerdo", xa), ("direito", f"{xb} - 0.06")):
            g.cyl_x(f"Terminal {nm} {i}", 0, z, x0, f"{r} + 0.003", 0.06, INOX, detail=ALL)
            g.cyl_x(f"Porca do terminal {nm} {i}", 0, z, x0 if nm == "esquerdo" else f"{xb} - 0.008", f"{r} + 0.006", 0.008, INOX, detail=FINE)
    c.preview_size = (2.0, 0.3, 1.1)
    return c
