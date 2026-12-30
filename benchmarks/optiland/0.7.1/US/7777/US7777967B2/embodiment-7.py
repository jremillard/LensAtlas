"""Zoom lens, 12 elements, 5.95 to 28.14 mm, f/2.62 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d13, d19, d22, d26
    1: (30.01, 1.0, 1.43, 3.1, 0.994103),
    2: (10.37, 2.99, 1.98, 9.44, 0.990015),
    3: (1.0, 7.83, 2.16, 22.64, 0.991286),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.000192903, -1.22795e-06, 3.57951e-09, -2.02836e-10),
    7: (0.0, -9.82733e-06, -2.63596e-07, 1.21776e-09, -2.35612e-11),
    12: (0.0, -0.000128128, -8.59852e-07, -7.26439e-09, -7.00848e-11),
    15: (0.0, 2.18288e-05, 1.01616e-06, -9.34034e-08, 4.76202e-09),
}  # fmt: skip


def rows(d6, d13, d19, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (16.978, 0.93, 1.7725),  # 1
        (8.549, 5.59, None),
        (1210.07, 1.21, 1.7725),
        (9.994, 0.8, None),
        (16.142, 2.59, 1.84666),  # 5
        (61.279, d6, None),
        (14.226, 2.03, 1.5841),
        (14.545, 0.1, None),
        (11.649, 3.99, 1.72825),
        (7.716, 3.0, 1.48749),  # 10
        (-100.0, 0.1, None),
        (9.398, 2.48, 1.5168),
        (330.01, d13, None),
        (INF, 1.35, None),
        (37.327, 0.8, 1.607),  # 15
        (6.977, 5.32, None),
        (17.884, 2.7, 1.5168),
        (-10.0, 0.8, 1.835),
        (-58.098, d19, None),
        (16.582, 0.8, 1.48749),  # 20
        (17.198, 1.66, 1.84666),
        (47.987, d22, None),
        (INF, 0.93, 1.54892),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7777967B2/embodiment-7")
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
