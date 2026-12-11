"""Guarda-corpo de barras verticais: gradil de aço pintado, montantes sobre chapas de base, barras quadradas a cada 12 cm."""

from _guarda_corpo import *

MAT = "Aço pintado preto"


def build():
    c = Component("Guarda-corpo de barras verticais", "railings", "guarda-corpo-gradil", "Generic")
    length_param(c)
    H = c.param("Altura", 1.1)
    desc = ("Gradil de aço pintado: montantes 50x50 mm a cada 1,5 m no máximo sobre chapas chumbadas, corrimão chato 60x30 mm, "
            "barras 20x20 mm com vão livre de até 10 cm (NBR 14718); trechos de até 6 m")
    c.type("Gradil 1,10 m", desc, Altura=1.1)
    c.type("Gradil 1,30 m", desc + "; altura para piscinas e mezaninos", Altura=1.3)
    grade(c, 0, H, MAT)
    c.preview_size = (2.0, 0.3, 1.1)
    return c
