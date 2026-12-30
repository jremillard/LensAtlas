"""Lithography system of four mirrors, 14 nm, NA 0.1, table III. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 892.55498  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.1662e-11, -1.0687e-16, 9.064e-21, -1.7143e-25),
    2: (0.0, -2.3473e-11, 2.2376e-15, -2.8488e-20, -1.6903e-24),
    3: (0.0, 8.1292e-09, 3.3199e-13, -1.4574e-16, 4.6711e-20),
    4: (0.0, 1.0401e-10, 9.6063e-16, -7.4783e-20, 5.1145e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1369.43678, -205.01032, "mirror"),  # 1
    (-23863.0, 275.74878, "mirror"),
    (386.7155, -405.3808, "mirror"),
    (521.7809, 455.3808, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805365A/table-iii")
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
