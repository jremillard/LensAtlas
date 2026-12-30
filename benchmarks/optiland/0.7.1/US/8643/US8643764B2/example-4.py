"""Zoom lens, 10 elements, 6.05 to 23.46 mm, f/1.83 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d15, d18, d20
    1: (32.23, 4.94, 3.64, 2.636622),
    2: (19.19, 7.27, 4.55, 2.640158),
    3: (10.76, 11.98, 5.07, 2.633201),
    4: (3.46, 17.25, 7.45, 2.627325),
    5: (2.04, 31.53, 3.53, 2.610009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.37238e-05, -6.54835e-07, 4.03157e-09, -1.09254e-11),
    2: (-0.946, 5.66356e-05, -2.14616e-07, 0.0, 0.0),
    6: (-1.084, -1.19254e-05, -5.23897e-07, 0.0, 0.0),
    7: (0.0, 1.80444e-06, -4.52219e-07, 0.0, 0.0),
    13: (0.0, 2.49051e-05, -8.13475e-07, 0.0, 0.0),
    19: (0.0, -9.38811e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-153.38, 1.2, 1.85135),  # 1
        (10.688, 6.2, None),
        (25.676, 1.97, 1.94595),
        (65.236, d4, None),
        (INF, 0.34, None),  # 5
        (19.232, 2.01, 1.7432),
        (-143.531, 0.1, None),
        (7.995, 2.6, 1.816),
        (13.368, 0.86, 1.80518),
        (5.94, 1.98, None),  # 10
        (-500.0, 0.7, 1.72151),
        (13.109, 2.5, 1.51633),
        (-18.855, 0.5, None),
        (INF, 0.1, 1.51),
        (INF, d15, None),  # 15
        (27.081, 2.9, 1.72916),
        (-22.521, 0.7, 1.7552),
        (-85.481, d18, None),
        (42.501, 1.5, 1.58313),
        (5293.592, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643764B2/example-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
