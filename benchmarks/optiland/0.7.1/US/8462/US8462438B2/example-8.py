"""Projection lens, 8 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (0.0, -0.081378, 0.11302, -0.4911, 0.85615, -0.18103, -0.58296, -0.28577, 0.39348, 0.76099, 0.196, -0.91009, 0.093336),
    4: (0.0, -0.062113, -0.34139, 0.6278, -1.0743, 0.20796, 0.70159, 0.10821, -1.063, -1.3032, 1.0621, 4.2923, -4.2532),
    11: (0.0, 0.0, 0.084594, -0.05997, -0.024281, 0.0025528, 0.0058472, 0.0017121, -0.0017548, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, 0.062234, -0.0139, 0.0059951, 0.0049033, 0.002844, 0.0027248, 0.0031935, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.0, -0.10251, -0.13675, 0.048353, -0.021652, -0.046927, -0.026053, 0.031629, 0.005743, 0.0080827, 0.0021706, 0.0015645),
    14: (0.0, 0.0, -0.096891, -0.11247, 0.026821, 0.047459, -0.053018, -0.028285, 0.027481, 0.0022785, 0.0026024, -0.00019497, 3.031e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.979, 0.09, 1.5714),  # 1
    (1.041, 0.28, None),
    (1.737, 0.13, 1.491),
    (0.917, 1.2, None),
    (2.642, 0.25, 1.834),  # 5
    (-6.238, 1.73, None),
    (-1.109, 0.06, 1.7847),
    (3.63, 0.01, None),
    (4.383, 0.31, 1.5891),
    (-1.958, 0.02, None),  # 10
    (3.791, 0.64, 1.5163),
    (-1.296, 0.01, None),
    (2.104, 0.36, 1.491),
    (INF, 0.7, None),
    (INF, 1.63, 1.5163),  # 15
    (INF, -0.004513671, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462438B2/example-8")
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
