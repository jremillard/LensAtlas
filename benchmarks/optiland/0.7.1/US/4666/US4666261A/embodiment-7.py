"""Projection lens, 4 elements, 160.02 mm, f/1.25. Optiland 0.7.1.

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
DISTANCE = 1306.406275  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.93688, -6.62619e-08, 1.74887e-13, -3.9732e-16, -4.99909e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (850.0, 7.0, 1.492),  # 1
    (INF, 134.0, None),
    (4816.977, 18.0, 1.51633),
    (-186.937, 1.0, None),
    (150.782, 20.0, 1.51633),  # 5
    (1149.002, 149.0, None),
    (-97.338, 4.0, 1.51633),
    (INF, 3.71, None),
    (INF, 10.0, 1.51633),
    (INF, 0.002497, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666261A/embodiment-7")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
