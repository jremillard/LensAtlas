"""Projection lens, 13 elements, focal length 1, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.0, -0.007197, 0.01402, -0.002063, -0.0003514, 0.0001356, -8.434e-06, -1.271e-06, 1.224e-07, 1.082e-08, -1.143e-09),
    2: (-3.798, -0.008732, 0.01322, -0.002012, -4.304e-05, 1.15e-05, -1.56e-06, 1.807e-06, -9.642e-08, -5.912e-08, 6.15e-09),
    15: (0.0, 0.0, 0.01108, 0.0, 0.0003978, 0.0, -5.396e-05, 0.0, 1.186e-05, 0.0, 0.0),
    16: (0.0, 0.0, 0.01152, 0.0, 0.0004553, 0.0, -5.034e-05, 0.0, 1.469e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.555, 1.164, 1.491),  # 1
    (-16.59, 1.164, None),
    (14.087, 0.382, 1.84666),
    (5.304, 3.005, None),
    (-10.038, 0.258, 1.6516),  # 5
    (3.324, 2.814, 1.60342),
    (-3.324, 0.258, 1.804),
    (78.839, 14.723, None),
    (INF, 2.166, None),
    (4.629, 0.75, 1.84666),  # 10
    (15.751, 1.579, None),
    (-17.087, 0.199, 1.804),
    (2.782, 1.677, 1.497),
    (-4.932, 0.033, None),
    (-4.446, 0.416, 1.491),  # 15
    (-7.151, 0.033, None),
    (12.318, 1.321, 1.48749),
    (-2.995, 0.216, 1.834),
    (6.936, 1.315, 1.497),
    (-6.024, 0.05, None),  # 20
    (22.705, 1.602, 1.497),
    (-4.134, 3.904, None),
    (INF, 6.185, 1.51633),
    (INF, 0.001198076, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7436597B2/example-5")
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
