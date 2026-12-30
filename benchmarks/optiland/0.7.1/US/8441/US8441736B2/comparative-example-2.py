"""Projection lens, 5 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.18674, -0.011005, -0.93307, 2.0649, -0.059625, -3.4499, 3.5957, -1.2669, 0.031473, 0.018677, 0.0094389, 0.0043585),
    2: (-1.0, -0.19549, -0.070102, -0.01878, -0.60384, 2.0242, 1.8414, -7.6922, 5.3512, -0.32493, -0.1928, -0.1017, -0.049804),
    10: (0.0, 0.0, -0.091455, -0.013967, 0.074936, -0.035507, -0.037974, 0.0018274, 0.017676, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.0435, 0.068161, -0.095489, 0.010365, 0.037089, 0.0017592, -0.013582, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.937, 0.15, 1.491),  # 1
    (0.667, 1.47, None),
    (1.377, 0.35, 1.5969),
    (-13.567, 0.28, None),
    (INF, 1.02, None),  # 5
    (-0.639, 0.06, 1.8052),
    (8.543, 0.0, None),
    (7.859, 0.48, 1.49),
    (-0.799, 0.01, None),
    (1.791, 0.62, 1.65),  # 10
    (-1.504, 0.46, None),
    (INF, 1.54, 1.5163),
    (INF, -0.009360926, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8441736B2/comparative-example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
