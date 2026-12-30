"""Miniature camera lens, 5 elements, 4.13 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.33169, 0.055605, 0.083407, -0.11663, 0.112649, -0.01969),
    2: (419.5454, 0.164087, -0.30518, 0.601584, -0.61699, 0.24602),
    4: (102.2433, 0.283172, -0.43211, 0.502069, -0.24476, -0.02826),
    5: (13.07666, 0.164354, -0.19851, 0.0924, 0.143403, -0.13529),
    6: (0.0, -0.05233, -0.00193, -0.01973, -0.02135, 0.022495),
    7: (0.0, -0.013, 0.005104, 0.008838, 0.001294, -0.00381),
    8: (-0.5149, 0.029173, -0.149, 0.167561, -0.04388, 0.0),
    9: (-0.53573, 0.111875, -0.04802, -0.00444, 0.021025, -0.00252),
    10: (-200.0, -0.11038, 0.022367, -4.9e-05, -0.000211, 1.81e-06),
    11: (-8.97719, -0.07827, 0.017472, -0.00362, 0.000352, -1.01e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.404268, 0.633157, 1.535),  # 1
    (-20.3075, 0.065565, None),
    (INF, 0.04781, None),
    (-9.41436, 0.236474, 1.632),
    (3.536815, 0.350823, None),  # 5
    (-17.3117, 0.326268, 1.632),
    (-11.9557, 0.32006, None),
    (-1.86311, 0.78298, 1.535),
    (-1.06311, 0.293306, None),
    (4.742773, 0.439353, 1.535),  # 10
    (1.260459, 0.432498, None),
    (INF, 0.21, 1.5168),
    (INF, 0.790859, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8743484B2/example-4")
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
