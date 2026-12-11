"""Guarda-corpo de mureta: alvenaria rebocada com peitoril de granito, só ou com vidro ou gradil por cima."""

from _guarda_corpo import *

STONE = "Granito"


def build():
    c = Component("Guarda-corpo de mureta", "railings", "guarda-corpo-mureta", "Generic")
    length_param(c)
    H = c.param("Altura", 1.1)
    M = c.param("AlturaMureta", 1.1)
    E = c.param("Espessura", 0.15)
    K = c.param("Complemento", 0, "Number")  # 0 nothing, 1 glass, 2 picket railing
    c.material(STONE, (70, 70, 75), "Generic", "Polished")
    c.type("Mureta 1,10 m", "Mureta de alvenaria rebocada, 15 cm, com peitoril de granito com pingadeiras", AlturaMureta=1.1, Complemento=0)
    c.type("Mureta 0,40 m com vidro",
           "Mureta de alvenaria rebocada de 40 cm com peitoril de granito, vidro laminado temperado 8+8 mm em perfil U de alumínio "
           "e corrimão de inox até 1,10 m", AlturaMureta=0.4, Complemento=1)
    c.type("Mureta 0,40 m com gradil",
           "Mureta de alvenaria rebocada de 40 cm com peitoril de granito, gradil de aço pintado com barras a cada 12 cm até 1,10 m",
           AlturaMureta=0.4, Complemento=2)

    zp = f"({M} - 0.03)"  # underside of the sill
    ew = f"({E} - 0.04)"  # the block, inside 2 cm of plaster
    c.box("Mureta simplificada", f"-{L}/2", f"-{E}/2", 0, L, E, zp, "Reboco", detail=COARSE, in_plan=True)
    c.box("Alvenaria", f"-{L}/2 + 0.02", f"-{ew}/2", 0, f"{L} - 0.04", ew, zp, "Alvenaria", in_plan=True)
    for nm, y in (("frontal", f"-{E}/2"), ("posterior", f"{ew}/2")):
        c.box(f"Reboco {nm}", f"-{L}/2", y, 0, L, 0.02, zp, "Reboco", in_plan=True)
    for nm, x in (("esquerda", f"-{L}/2"), ("direita", f"{L}/2 - 0.02")):
        c.box(f"Reboco da cabeceira {nm}", x, f"-{ew}/2", 0, 0.02, ew, zp, "Reboco", in_plan=True)
    c.box("Peitoril", f"-{L}/2", f"-{E}/2 - 0.025", zp, L, f"{E} + 0.05", 0.03, STONE, detail=ALL, in_plan=True)
    for nm, y in (("frontal", f"-{E}/2 - 0.017"), ("posterior", f"{E}/2 + 0.012")):
        c.box(f"Pingadeira {nm}", f"-{L}/2", y, zp, L, 0.005, 0.005, STONE, detail=FINE, void=True)

    h = (0, 0, f"{zp}/2")  # inside the block
    glass_run(c, M, H, shown(f"1 - abs({K} - 1)"), h, tg=0.017, profile=(0.05, 0.06))
    grade(c, M, H, "Aço pintado preto", shown(f"1 - abs({K} - 2)"), h, pw=0.04, bw=0.016, rail=(0.05, 0.03), low=(0.016, 0.03),
          plate=0.08, name="do gradil")
    c.preview_size = (2.0, 0.3, 1.1)
    return c
