"""Viewfinder, 5 elements, 52.43 to 50.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.44, 2.28),
    2: (0.7, 4.0),
    3: (4.04, 0.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.22533, 8.19944e-07, -2.20569e-07, 1.71777e-10, 2.06967e-12),
    8: (0.912674, -1.62878e-05, -2.56717e-07, -2.36385e-10, 3.61096e-12),
    10: (1.3849, -1.32981e-05, 2.0145e-08, 1.54281e-09, -8.54007e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 0.6, None),  # 1
        (INF, 1.0, 1.58306),
        (INF, 3.3, None),
        (INF, 84.53, 1.51633),
        (INF, 0.9, None),  # 5
        (-155.465, 1.75, 1.58306),
        (53.653, d7, None),
        (27.744, 4.94, 1.5247),
        (-38.038, d9, None),
        (24.368, 5.7, 1.5247),  # 10
        (-60.857, 1.64, None),
        (-97.437, 1.82, 1.58306),
        (60.0, 1.73, None),
        (INF, 2.5, 1.49171),
        (16.782, 22.0, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8014074B2/example-5")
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
