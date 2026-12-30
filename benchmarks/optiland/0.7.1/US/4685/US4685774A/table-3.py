"""Projection lens for a television tube, 78.7 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.104e-07, -4.117e-10, 2.031e-14, 5.341e-17, 1.742e-20, -1.7e-22),
    2: (0.0, 2.855e-07, -1.463e-11, 1.566e-13, 5.37e-17, -1.997e-19, -5.61e-23),
    3: (-1.0, 4.013e-07, -8.469e-11, 3.911e-13, -2.213e-17, -1.322e-19, 5.739e-23),
    4: (-1.0, 3.167e-07, -2.928e-10, 4.604e-13, 1.383e-17, -2.322e-19, 9.63e-23),
    5: (0.01, -2.972e-06, 2.339e-09, -1.192e-12, 2.717e-15, -4.724e-18, 2.666e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (66.255, 8.0, 1.491),  # 1
    (191.051, 31.649, None),
    (77.116, 19.0, 1.491),
    (-82.903, 40.248, None),
    (-36.972, 2.0, 1.491),  # 5
    (INF, 7.354697, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4685774A/table-3")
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
print(json.dumps(out))
