"""Guarda-corpo de vidro com torres: torres tubulares de inox sobre canoplas, vidro laminado preso por presilhas, corrimão tubular de inox."""

from _guarda_corpo import *

INOX, GLASS = "Inox escovado", "Vidro temperado"
R = 0.0254  # torres and handrail: 2" tube
TG = 0.017  # laminated glass 8+8
SPAN = 1.2


def build():
    c = Component("Guarda-corpo de vidro com torres", "railings", "guarda-corpo-vidro-torres", "Generic")
    length_param(c)
    H = c.param("Altura", 1.1)
    desc = ("Torres de inox Ø 2\" a cada 1,2 m no máximo, vidro laminado temperado 8+8 mm preso por presilhas de inox, "
            "corrimão tubular de inox Ø 2\"; trechos de até 6 m")
    c.type("Vidro com torres 1,10 m", desc, Altura=1.1)
    c.type("Vidro com torres 1,20 m", desc, Altura=1.2)

    B = bays(L, 2 * R, SPAN)
    P = f"(({L} - {2 * R})/{B})"

    def xpost(b):
        return f"(-{L}/2 + {R} + {b}*{P})"

    h = (f"-{L}/2 + {R}", 0, f"{p(H)}/2")  # inside the first torre
    zc = f"({p(H)} - {R})"  # the handrail's axis
    zg0, zg1 = 0.1, f"({zc} - {R} - 0.06)"  # the glass
    clamps = (0.22, f"{zg1} - 0.15")

    c.cyl_x("Corrimão", 0, zc, f"-{L}/2", R, L, INOX, detail=ALL, in_plan=True)
    for nm, x in (("esquerda", f"-{L}/2 - 0.004"), ("direita", f"{L}/2")):
        c.cyl_x(f"Tampa do corrimão {nm}", 0, zc, x, R - 0.002, 0.004, INOX, detail=FINE)

    bmax = max_bays(2 * R, SPAN)
    for b in range(bmax + 1):
        g = Grp(c, shown(f"{B} - {b} + 1") if b else None, h)
        x = xpost(b)
        g.cyl(f"Torre {b + 1}", x, 0, 0, R, zc, INOX, detail=ALL, in_plan=True)
        g.rev(f"Canopla {b + 1}", "Front", [(x, 0), (f"{x} + 0.045", 0), (f"{x} + 0.045", 0.004, 0.04), (f"{x} + 0.03", 0.022), (x, 0.022)],
              0, x, INOX, detail=ALL)
        # clamps on the side of each bay the torre holds: right of all but the last, left of all but the first
        for side, keep in (("direita", f"{B} - {b}"), ("esquerda", f"{B} - {b} + 1")):
            if (side == "direita" and b == bmax) or (side == "esquerda" and b == 0):
                continue
            gs = Grp(c, both(shown(keep), shown(f"{B} - {b} + 1")) if b else shown(keep), h)
            s = 1 if side == "direita" else -1
            for i, zz in enumerate(clamps, 1):
                nm = f"Presilha {b + 1}{side[0]}.{i}"
                x0 = f"{x} + {R - 0.004}" if s > 0 else f"{x} - {R - 0.004} - 0.022"
                gs.box(f"{nm} - corpo", x0, -0.016, f"{p(zz)} - 0.025", 0.022, 0.032, 0.05, INOX, detail=ALL)
                xj = f"{x} + {s * (R + 0.012)}" if s > 0 else f"{x} - {R + 0.012} - 0.032"
                for nmj, y0 in (("frontal", -TG / 2 - 0.0075), ("posterior", TG / 2 + 0.0015)):
                    gs.box(f"{nm} - mordente {nmj}", xj, y0, f"{p(zz)} - 0.022", 0.032, 0.006, 0.044, INOX, detail=ALL)
                    gs.box(f"{nm} - borracha {nmj}", xj, -TG / 2 - 0.0015 if nmj == "frontal" else TG / 2,
                           f"{p(zz)} - 0.02", 0.032, 0.0015, 0.04, "Borracha", detail=FINE)
                xs = f"{x} + {s * (R + 0.028)}"
                gs.cyl_y(f"{nm} - parafuso", xs, zz, -TG / 2 - 0.0105, 0.005, 0.003, INOX, detail=FINE)

    for b in range(bmax):
        g = Grp(c, shown(f"{B} - {b}") if b else None, h)
        x0 = f"{xpost(b)} + {R + 0.02}"
        g.box(f"Vidro {b + 1}", x0, -TG / 2, zg0, f"{P} - {2 * R + 0.04}", TG, f"{zg1} - {zg0}", GLASS, detail=ALL, in_plan=True)
    c.preview_size = (2.0, 0.3, 1.1)
    return c
