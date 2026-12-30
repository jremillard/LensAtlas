"""Miniature camera lens, 5 elements, 3.391 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.16285, -0.024848, 0.009009, -0.14106, 0.1343, -0.1454, 0.0),
    2: (-36.038, 0.01068, -0.0096561, -0.060908, -0.36815, 0.54999, 0.0),
    4: (42.241, -0.030145, 0.32733, -0.68137, 0.74217, -0.17995, 0.0),
    5: (-7.6703, 0.14022, 0.22336, -0.46101, 0.6245, 0.0084205, 0.0),
    6: (-680.06, 0.0068815, -0.071967, 0.099475, -0.0017622, -0.2791, 0.0),
    8: (-151.44, -0.050609, 0.0046033, -0.23644, 0.18201, 0.010826, -0.13198),
    9: (13.452, 0.017108, -0.057928, 0.023421, 0.0032212, -0.011979, 0.0041626),
    10: (-15.81, -0.24579, 0.073575, 0.013228, -0.0075766, 0.00034911, 0.00011215),
    11: (-7.0223, -0.14484, 0.058135, -0.021283, 0.0039062, -0.00027554, 1.1492e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3147, 0.625, 1.53556),  # 1
    (-5.158, 0.0, None),
    (INF, 0.04, None),
    (8.4444, 0.3, 1.64),
    (1.6052, 0.2317, None),  # 5
    (9.0922, 0.355, 1.53556),
    (INF, 0.3228, None),
    (-3.3656, 0.4599, 1.64),
    (-5.2397, 0.0708, None),
    (1.5096, 0.5522, 1.53556),  # 10
    (1.1614, 0.1683, None),
    (INF, 0.3, 1.62),
    (INF, 0.44, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465193B2/embodiment-4")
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
