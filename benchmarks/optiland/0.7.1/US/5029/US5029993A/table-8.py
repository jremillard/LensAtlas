"""Projection lens for a television tube, wide angle, F/1. Optiland 0.7.1.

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
DISTANCE = 701.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.6508, -1.6176e-06, -3.367e-09, 2.5887e-12, -5.5889e-16),
    2: (2.2709, -1.6139e-06, -2.5776e-09, 2.6319e-12, -5.852e-16),
    5: (-156.527, 1.3274e-06, 2.1805e-10, -2.2953e-13, 3.2074e-17),
    6: (-34.167, -7.2389e-08, 1.5732e-09, -9.1082e-13, 1.2742e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (91.375, 7.049, 1.4936),  # 1
    (136.144, 18.453, None),
    (79.961, 17.3, 1.59096),
    (-104.859, 24.496, None),
    (246.48, 8.012, 1.4936),  # 5
    (-182.659, 22.6, None),
    (-40.024, 3.0, 1.62325),
    (-100.0, 2.0, 1.41),
    (INF, 13.8, 1.5401),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5029993A/table-8")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["focus"] = None  # this program cannot calculate it
print(json.dumps(out))
