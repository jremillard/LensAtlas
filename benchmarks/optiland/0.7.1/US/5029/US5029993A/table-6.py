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
    1: (-3.5246, -1.4882e-06, -3.3451e-09, 2.5818e-12, -5.5038e-16),
    2: (2.6171, -1.4875e-06, -2.6763e-09, 2.6856e-12, -6.0086e-16),
    5: (-254.18, 6.5455e-07, -3.3198e-10, 8.257e-13, -3.5901e-16),
    6: (-8.0572, 1.0179e-06, 7.8019e-10, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (89.5209, 7.049, 1.4936),  # 1
    (144.387, 21.124, None),
    (75.429, 18.3, 1.59096),
    (-114.739, 21.392, None),
    (795.357, 6.012, 1.4936),  # 5
    (-155.305, 25.6, None),
    (-38.854, 3.0, 1.51827),
    (-100.0, 1.939, 1.41),
    (INF, 13.3, 1.5401),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5029993A/table-6")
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
