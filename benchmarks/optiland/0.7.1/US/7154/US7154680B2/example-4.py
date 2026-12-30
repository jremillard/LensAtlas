"""Zoom lens, 11 elements, 6.46 to 31 mm, f/3.58 to 4.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d23
    1: (1.0, 6.4, 10.66, 9.61, 1.8),
    2: (8.92, 3.7, 3.82, 5.67, 7.37),
    3: (17.05, 1.0, 1.0, 6.3, 4.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.015, 3.50177e-05, 7.94243e-09, 2.91877e-09, -1.20085e-10),
    8: (-0.606, -0.000187418, 4.40367e-07, -8.67768e-07, 8.72107e-08),
    15: (-0.244, -9.38372e-06, 3.69153e-08, -2.88283e-07, 0.0),
    16: (0.0, 0.000136917, -9.90255e-07, -4.95194e-07, 7.90654e-09),
}  # fmt: skip


def rows(d6, d11, d14, d19, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (74.395, 1.0, 1.84666),  # 1
        (17.823, 1.8, None),
        (INF, 9.87, 1.834),
        (INF, 0.1, None),
        (35.551, 2.74, 1.72916),  # 5
        (-17.149, d6, None),
        (-21.18, 0.8, 1.8061),
        (5.516, 0.72, None),
        (8.846, 1.05, 1.497),
        (6.611, 1.56, 1.84666),  # 10
        (10.991, d11, None),
        (INF, 0.5, None),
        (12.024, 1.31, 1.84666),
        (23.772, d14, None),
        (9.006, 2.03, 1.58313),  # 15
        (-48.129, 0.49, None),
        (19.488, 1.98, 1.497),
        (-12.052, 1.0, 1.80518),
        (35.997, d19, None),
        (12.563, 2.35, 1.497),  # 20
        (-10.563, 0.55, None),
        (-6.788, 0.89, 1.804),
        (-19.068, d23, None),
        (INF, 0.76, 1.54771),
        (INF, 0.55, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7154680B2/example-4")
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
