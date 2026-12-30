"""Zoom lens, 8 elements, 6.62 to 31.92 mm, f/3.82 to 6.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d13, d15
    1: (1.08, 16.18, 3.37, 4.47),
    2: (4.6, 8.04, 9.15, 6.07),
    3: (10.35, 1.25, 13.36, 10.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.954, -3.2164e-05, -1.17107e-06, 3.37096e-08, -3.95839e-10),
    2: (1.852, 2.70853e-06, -3.24208e-07, 2.39365e-09, 0.0),
    3: (-1.337, 0.000153272, 3.75051e-06, -2.58664e-07, 4.18276e-09),
    4: (-1.391, -2.69176e-05, 3.0362e-05, -1.45128e-06, 2.37199e-08),
    8: (-0.615, -0.000241219, -1.54777e-05, 4.02754e-06, -2.74462e-07),
    14: (1.437, 1.74789e-05, 4.967e-06, -3.76911e-07, 7.93541e-09),
}  # fmt: skip


def rows(d2, d6, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (27.07, 2.85, 1.497),  # 1
        (-31.995, d2, None),
        (-15.391, 0.79, 1.8061),
        (6.717, 1.51, None),
        (13.743, 1.68, 1.92286),  # 5
        (45.153, d6, None),
        (INF, -0.2, None),
        (5.286, 1.54, 1.7432),
        (-41.141, 0.1, None),
        (8.319, 1.27, 1.57099),  # 10
        (86.109, 0.01, 1.56384),
        (86.109, 1.1, 1.80518),
        (3.328, d13, None),
        (17.711, 2.64, 1.52542),
        (-18.916, d15, None),  # 15
        (INF, 0.81, 1.54771),
        (INF, 0.57, None),
        (INF, 0.47, 1.51633),
        (INF, 0.62, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7576927B2/example-8")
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
