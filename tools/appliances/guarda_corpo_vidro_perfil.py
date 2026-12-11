"""Guarda-corpo de vidro autoportante: vidro laminado temperado engastado num perfil U de alumínio no piso, corrimão de inox em U."""

from _guarda_corpo import *


def build():
    c = Component("Guarda-corpo de vidro autoportante", "railings", "guarda-corpo-vidro-perfil", "Generic")
    length_param(c)
    H = c.param("Altura", 1.1)
    desc = ("Vidro laminado temperado 10+10 mm engastado em perfil U de alumínio fixado no piso, gaxetas e calços, "
            "corrimão de inox em U sobre o vidro; painéis de até 1,2 m, trechos de até 6 m")
    c.type("Vidro autoportante 1,10 m", desc, Altura=1.1)
    c.type("Vidro autoportante 1,20 m", desc, Altura=1.2)
    glass_run(c, 0, H)
    c.preview_size = (2.0, 0.3, 1.1)
    return c
