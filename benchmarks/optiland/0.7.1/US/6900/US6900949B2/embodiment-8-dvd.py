"""Collimator and objective for DVD and CD, DVD, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.18  # no value depends on it
DISTANCE = 15.41  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.0001135, 6.267e-07, 1.543e-09, 0.0, 0.0),
    5: (-0.5, -0.000649, 0.0009602, -0.0008344, 0.0005934, -0.0002938),
    6: (0.0, 0.03487, -0.00565, -0.004959, 0.0025, -0.000372),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.67, 1.2, 1.54082),  # 1
    (-11.5, 1.0, None),
    (INF, 4.0, 1.51452),
    (INF, 4.0, None),
    (1.464, 1.4, 1.54082),  # 5
    (-6.0, 1.17, None),
    (INF, 0.6, 1.5803),
    (INF, -0.0020641, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6900949B2/embodiment-8-dvd")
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
