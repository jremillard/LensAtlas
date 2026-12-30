"""Miniature camera lens, 6 elements, 5.6 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.35, 0.009, 0.025, -0.076, 0.219, -0.381, 0.371, -0.186, 0.036, 0.0),
    2: (0.0, 0.074, -0.048, -0.066, 0.191, -0.258, 0.17, -0.048, 0.004, 0.0),
    3: (0.0, 0.007, -0.06, 0.701, -4.005, 13.613, -27.505, 32.899, -21.361, 5.831),
    4: (-8.405, 0.0, 0.211, -1.845, 6.688, -14.564, 17.127, -5.097, -7.031, 4.856),
    6: (-99.0, 0.001, -0.151, -0.819, 1.547, -2.024, 3.228, -2.592, 0.0, 0.0),
    7: (80.652, 0.208, 1.053, -16.708, 142.469, -747.274, 2454.835, -4898.83, 5413.925, -2537.0),
    8: (99.0, 0.122, 0.347, -1.35, 9.952, -33.312, 59.873, -59.445, 25.598, 0.0),
    9: (99.0, -0.026, 0.283, -0.78, 5.214, -16.852, 30.585, -29.373, 11.099, 0.0),
    10: (3.952, 0.064, -1.153, 3.086, -5.298, 6.16, -4.674, 2.189, -0.569, 0.062),
    11: (70.469, 0.096, -0.73, 1.856, -2.874, 2.725, -1.593, 0.561, -0.11, 0.009),
    12: (-99.0, -0.159, 0.496, -0.585, 0.325, -0.07, -0.012, 0.009, -0.002, 0.0),
    13: (0.0, -0.233, 0.363, -0.375, 0.295, -0.177, 0.074, -0.019, 0.003, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4056, 0.9417, 1.544),  # 1
    (-43.4165, 0.16, None),
    (11.032, 0.23, 1.661),
    (2.0239, 0.1168, None),
    (INF, 0.1, None),  # 5
    (-31.2658, 0.2326, 1.6504),
    (-7.3295, 0.1, None),
    (-21.7194, 0.23, 1.544),
    (8.3983, 1.0848, None),
    (-3.8, 0.23, 1.544),  # 10
    (25.953, 0.1397, None),
    (-10.9009, 0.5845, 1.65),
    (-9.3863, 0.1002, None),
    (INF, 0.2, 1.519),
    (INF, 0.5576, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11474326B2/example-2")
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
