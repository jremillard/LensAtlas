"""Zoom lens, 10 elements, 39.26 to 106.32 mm, f/3.89 to 8.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d20
    1: (0.8, 3.34, 12.96, 8.02577),
    2: (4.76, 6.23, 6.07, 26.919357),
    3: (10.95, 5.24, 0.79, 56.500649),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 5.34714e-05, 6.61108e-08, -7.34139e-10),
}  # fmt: skip


def rows(d4, d7, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-62.99, 1.2, 1.80518),  # 1
        (-186.038, 0.15, None),
        (24.637, 2.87, 1.48749),
        (-136.398, d4, None),
        (144.234, 1.0, 1.51633),  # 5
        (50.23, 2.58, None),
        (INF, d7, None),
        (-15.678, 0.8, 1.48749),
        (53.939, 1.64, None),
        (21.151, 1.88, 1.80518),  # 10
        (433.396, 2.02, None),
        (27.232, 1.0, 1.84666),
        (10.876, 5.22, 1.58313),
        (-22.514, d14, None),
        (-27.749, 2.6, 1.84666),  # 15
        (-20.157, 0.2, None),
        (-29.163, 1.3, 1.6968),
        (-73733.961, 3.48, None),
        (-22.636, 1.5, 1.6968),
        (-134.051, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-15")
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
