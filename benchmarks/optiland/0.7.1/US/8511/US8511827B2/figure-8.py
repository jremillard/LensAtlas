"""Projection lens for a head-worn display, telecentric, 21.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -8.95e-06, 6.83e-09, -1.56e-11, 2.28e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (151.9831514, 7.199, 1.772499),  # 1
    (18.31108732, 18.74851, None),
    (37.26417226, 4.646097, 1.772499),
    (-51.05918244, 9.065786, None),
    (INF, 11.41511, None),  # 5
    (-14.31228599, 4.642326, 1.84666),
    (121.7152043, 6.393417, 1.6779),
    (-20.60785676, 0.1, None),
    (60.8179454, 5.789755, 1.772499),
    (-38.94828517, 29.99994, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8511827B2/figure-8")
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
