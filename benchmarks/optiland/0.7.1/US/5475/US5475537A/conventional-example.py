"""Objective for optical discs, old form for comparison. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 0.2  # no value depends on it
DISTANCE = 23.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.86603, 0.00054749, -8.4538e-05, 3.9328e-06, -6.9265e-07),
    2: (-10.268, -0.0005856, 7.5018e-05, -1.5281e-05, 7.5722e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.755, 3.25, 1.5031),  # 1
    (-4.558, 0.11, None),
    (INF, 1.25, 1.51072),
    (INF, 2.2908, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5475537A/conventional-example")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
