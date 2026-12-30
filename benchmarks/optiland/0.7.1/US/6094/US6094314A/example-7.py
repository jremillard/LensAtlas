"""Zoom lens, 4 elements, 5.3 to 16 mm, f/2.71 to 2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d4, d5, d7, d9, d12
    1: (1.9213, 47.12811, 4.22036, 2.81446, 3.53461, 7.052732),
    2: (20.95812, 28.12274, 3.81721, 2.68642, 4.19918, 6.897587),
    3: (39.02161, 10.00368, 2.14906, 3.53147, 6.58813, 5.367176),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.7325952, 1.517283e-05, -2.702726e-07, 1.789347e-09, -4.480393e-12),
    6: (32.72755, -2.146373e-05, -4.704492e-05, 8.698911e-06, -3.794002e-07),
    10: (74.06183, -5.336351e-08, -3.092109e-09, 1.009923e-10, 0.0),
}  # fmt: skip


def rows(d2, d4, d5, d7, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (48.219433, 6.944078, 1.517277),  # 1
        (212.231179, d2, None),
        (-143.65686, 2.134578, 1.582672),
        (17.998891, d4, None),
        (INF, d5, None),  # 5
        (-23.185153, 8.328745, 1.51633),
        (-9.7073, d7, None),
        (25.5867, 4.434599, 1.51633),
        (-19.609329, d9, None),
        (87560.744, 0.0, 1001.0),  # 10
        (INF, 1.5, 1.49241),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094314A/example-7")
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
