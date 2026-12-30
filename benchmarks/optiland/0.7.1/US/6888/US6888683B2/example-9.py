"""Zoom lens, 7 elements, 6.95 to 19.82 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d4, d11, d13, d17
    1: (15.86, 4.96, 1.71, 2.104232),
    2: (8.6, 6.2, 5.23, 2.099385),
    3: (1.53, 2.4, 16.16, 2.101094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00024501, -6.228e-06, 1.48644e-07, -8.12579e-09),
    6: (0.0, -6.14955e-05, -6.39531e-07, 1.80803e-06, -5.98804e-08),
    7: (0.0, 0.000131188, 1.56612e-05, 3.93817e-07, 0.0),
    14: (0.0, -0.000138609, 1.35937e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (63.193, 1.5, 1.7433),  # 1
        (6.445, 3.07, None),
        (10.523, 1.37, 1.92286),
        (15.012, d4, None),
        (INF, 0.34, None),  # 5
        (8.697, 1.68, 1.730022),
        (-73.414, 0.23, None),
        (8.028, 1.91, 1.585982),
        (-91.083, 0.47, None),
        (-589.742, 0.91, 1.850011),  # 10
        (5.055, d11, None),
        (19.896, 1.55, 1.586021),
        (-70.648, d13, None),
        (18.366, 1.66, 1.73077),
        (100.005, 0.75, None),  # 15
        (INF, 3.42, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888683B2/example-9")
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
