"""Zoom lens, 12 elements, 3.33 to 31.62 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d11, d13, d19, d26
    1: (0.5, 19.14, 7.74, 0.76, 1.17588),
    2: (11.0, 8.64, 5.96, 2.54, 1.19598),
    3: (17.25, 2.39, 6.41, 2.09, 1.20907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.078911, 0.00015557, 3.0312e-05, -7.4942e-06, 7.7209e-07, -2.9573e-08),
    12: (0.0, -0.00085867, 1.9377e-05, -1.4266e-06, 5.7659e-08, 4.6008e-09),
    13: (0.0, -0.00085124, 3.4395e-05, -2.9206e-06, 1.5567e-07, 0.0),
    17: (-1.1736, -0.00031058, 2.5757e-06, -8.23e-08, 1.5942e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d19, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (36.237, 1.2, 1.84666),  # 1
        (19.562, 5.4, 1.7432),
        (INF, 0.2, None),
        (18.043, 2.9, 1.497),
        (37.355, d5, None),  # 5
        (116.723, 0.5, 1.883),
        (5.533, 3.2, None),
        (-9.634, 0.05, 1.51313),
        (-10.555, 0.75, 1.6968),
        (8.694, 1.6, 1.84666),  # 10
        (-32.841, d11, None),
        (130.432, 1.6, 1.68893),
        (-24.437, d13, None),
        (-10.843, 0.86, 1.84666),
        (36.576, 1.8, 1.6968),  # 15
        (-12.542, 0.2, None),
        (12.765, 0.05, 1.51313),
        (14.59, 2.75, 1.58313),
        (-11.955, d19, None),
        (INF, 0.2, 1.5488),  # 20
        (INF, 0.75, 1.51633),
        (INF, 0.45, None),
        (INF, 13.3, 1.51633),
        (INF, 0.45, None),
        (INF, 0.7, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215485B2/example-4")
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
