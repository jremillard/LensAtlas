"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.5, table 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 5.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.70077e-09, 1.82932e-14, -5.29905e-20, 2.0671e-23, -1.83423e-28),
    7: (0.0, 2.07134e-09, 1.5002e-14, -3.86833e-20, 1.67858e-23, -1.55791e-28),
    9: (0.0, -6.07519e-13, -2.81197e-19, 2.59956e-25, 0.0, 0.0),
    11: (0.0, 2.07134e-09, 1.5002e-14, -3.86833e-20, 1.67858e-23, -1.55791e-28),
    12: (0.0, 2.70077e-09, 1.82932e-14, -5.29905e-20, 2.0671e-23, -1.83423e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 100.0, 1.627429),  # 1
    (INF, 0.0, None),
    (INF, 53.7328, 1.474541),
    (-183.807, 0.0, None),
    (-183.807, 34.1225, 1.602174),  # 5
    (-387.935, 10.33, None),
    (-386.276, 165.1499, 1.579311),
    (-355.356, 951.1648, None),
    (-1319.027, -951.1648, "mirror"),
    (-355.356, -165.1499, 1.579311),  # 10
    (-386.276, -10.33, None),
    (-387.935, -34.1225, 1.602174),
    (-183.807, 0.0, None),
    (-183.807, -53.7328, 1.474541),
    (INF, 0.0, None),  # 15
    (INF, -100.0, 1.627429),
    (INF, -5.5, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
