"""Projection lens, 4 elements, 7.8 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.0004193, -4.3348e-05, 6.5887e-07, 2.5844e-08),
    9: (0.0, -0.00015557, -4.4574e-05, 8.6221e-07, -7.6348e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (137.562, 1.37, 1.8467),  # 1
    (-15.813, 1.34, None),
    (INF, 2.01, None),
    (-3.239, 0.6, 1.8467),
    (27.575, 0.19, None),  # 5
    (-57.519, 2.69, 1.7725),
    (-4.345, 0.1, None),
    (21.377, 2.5, 1.6935),
    (-10.589, 2.03, None),
    (INF, 9.0, 1.7725),  # 10
    (INF, 2.1, 1.5163),
    (INF, 0.007673811, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-5")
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
