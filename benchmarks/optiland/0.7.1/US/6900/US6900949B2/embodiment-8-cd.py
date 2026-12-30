"""Collimator and objective for DVD and CD, CD, NA 0.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it
DISTANCE = 9.28  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.006, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0052, 0.00023, -0.0001, 0.0, 0.0),
    5: (-0.5, -0.000649, 0.0009602, -0.0008344, 0.0005934, -0.0002938),
    6: (0.0, 0.03487, -0.00565, -0.004959, 0.0025, -0.000372),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.67, 1.2, 1.53677),  # 1
    (-11.5, 1.03, None),
    (INF, 4.0, 1.51118),
    (INF, 4.2, None),
    (1.464, 1.4, 1.53677),  # 5
    (-6.0, 0.98, None),
    (INF, 1.2, 1.57346),
    (INF, -0.0046318, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6900949B2/embodiment-8-cd")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
