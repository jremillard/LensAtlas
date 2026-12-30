"""Lithography system of four mirrors, 14 nm, NA 0.1, table II. Optiland 0.7.1.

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
DISTANCE = 892.51141  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.7349e-11, -1.5779e-16, 4.3699e-21, -6.4418e-26),
    2: (0.0, -8.1042e-12, 1.2909e-15, -5.875e-20, 9.9111e-25),
    3: (0.0, 8.2061e-09, 1.7742e-13, -1.1298e-17, 0.0),
    4: (0.0, 1.0486e-10, 5.8904e-16, -3.7953e-21, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1372.10112, -204.91448, "mirror"),  # 1
    (-25649.0, 275.72702, "mirror"),
    (386.49655, -405.3808, "mirror"),
    (521.7809, 455.3808, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805365A/table-ii")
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
