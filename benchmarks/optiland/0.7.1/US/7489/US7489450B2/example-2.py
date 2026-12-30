"""Zoom lens, 10 elements, 5.32 to 15.31 mm, f/2.57 to 4.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d10, d19, d25
    1: (0.705, 15.694, 1.012, 1.193463),
    2: (2.674, 7.284, 8.099, 1.196685),
    3: (5.02, 2.389, 16.776, 1.201838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00024300932, 1.2866981e-06, -1.4751465e-07, 2.4307973e-09),
    8: (0.0, -0.0005527701, -1.8402576e-05, 3.0852912e-07, -5.352765e-08),
    19: (0.0, 0.00035883267, 2.6263261e-05, -1.0573402e-06, 1.2294987e-07),
    20: (0.0, 8.9103677e-05, 2.0305702e-06, 7.9507607e-07, -5.7337556e-09),
    21: (0.0, 0.00086468435, -8.8834146e-06, 4.790794e-06, 5.5713045e-09),
}  # fmt: skip


def rows(d6, d10, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (18.175, 0.8, 1.84666),  # 1
        (7.752, 3.518, None),
        (INF, 10.4, 1.84666),
        (INF, 0.32, None),
        (33.875, 3.258, 1.64769),  # 5
        (-13.427, d6, None),
        (-11.99, 1.5, 1.522),
        (5.162, 2.028, None),
        (9.886, 5.0, 1.71736),
        (26.076, d10, None),  # 10
        (INF, 0.8, None),
        (19.398, 4.0, 1.84666),
        (10.989, 1.288, None),
        (11.847, 3.345, 1.48749),
        (-15.384, 0.2, None),  # 15
        (6.545, 4.078, 1.48749),
        (9.418, 0.01, 1.514),
        (9.418, 1.2, 1.84666),
        (6.401, d19, None),
        (6.009, 2.66, 1.522),  # 20
        (6.183, 6.66, None),
        (INF, 1.5, 1.5168),
        (INF, 0.7, None),
        (INF, 0.75, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7489450B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
