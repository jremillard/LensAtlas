"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 493.9384  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    1: (-27.686599, 1.32694e-15, 2.00546e-20, -8.49471e-25),
    2: (-3.998204, 4.03849e-15, -6.15047e-20, 2.73303e-25),
    3: (0.424198, 1.58766e-15, -8.27965e-20, 2.80328e-24),
    4: (0.023155, 2.46048e-17, -1.08266e-22, 3.75259e-28),
    5: (2.902916, 1.55628e-12, -6.71619e-17, -5.30379e-21),
    6: (0.072942, 2.96285e-16, 3.99125e-21, 4.55007e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3144.6540880503, -413.0257, "mirror"),  # 1
    (1053.4299679757, 747.822, "mirror"),
    (788.9421863166, -498.5484, "mirror"),
    (807.4283407348, 889.9014, "mirror"),
    (303.1295090514, -281.5288, "mirror"),  # 5
    (360.2785673883, 341.449, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985210B2/table-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
