"""Zoom lens, 9 elements, 6.6 to 31.91 mm, f/2.8 to 5.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d14
    1: (1.1, 11.12, 2.78),
    2: (4.33, 7.48, 4.33),
    3: (6.92, 4.21, 6.8),
    4: (8.55, 2.37, 8.98),
    5: (9.45, 0.7, 12.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-2.064, 1.94094e-05, 1.16844e-05, -3.83705e-07, 4.75767e-09),
    5: (0.0, -0.000811256, -8.10969e-06, 3.79322e-07, -7.17961e-08),
    9: (0.0, -0.00100753, 4.09967e-08, -4.44294e-06, 9.40707e-08),
    12: (0.0, 0.0046978, -4.89948e-06, -1.77698e-05, 4.35255e-06),
    13: (-2092.754, -0.000281666, -9.50198e-05, -0.00023597, 3.17349e-05),
    14: (0.0, 0.000847602, -0.000758376, -1.96245e-05, 1.18487e-05),
}  # fmt: skip


def rows(d3, d7, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (15.992, 0.9, 1.84666),  # 1
        (12.619, 3.4, 1.497),
        (-117.88, d3, None),
        (-15.197, 1.0, 1.8061),
        (4.971, 1.3, None),  # 5
        (8.781, 1.8, 1.92286),
        (29.416, d7, None),
        (INF, 0.0, None),
        (3.859, 2.8, 1.497),
        (-93.989, 0.5, 1.6727),  # 10
        (6.025, 1.5, 1.58913),
        (-8.038, 1.72, None),
        (-43.943, 1.0, 1.6935),
        (5.308, d14, None),
        (489.427, 1.8, 1.48749),  # 15
        (-9.935, 1.5, None),
        (INF, 0.53, 1.51633),
        (INF, 0.6, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764439B2/example-5")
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
