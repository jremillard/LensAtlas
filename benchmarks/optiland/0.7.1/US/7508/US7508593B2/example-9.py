"""Zoom lens, 14 elements, 6.44 to 62.36 mm, f/3.57 to 5.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d25, d28
    1: (0.7, 14.44, 15.67, 4.96, 11.3),
    2: (8.77, 6.37, 6.98, 12.9, 11.99),
    3: (14.64, 0.5, 0.5, 28.39, 3.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -4.31402e-06, -1.83743e-07, 4.94881e-10, -9.4038e-13),
    8: (0.0, 2.32835e-06, -2.37973e-07, 1.22776e-09, -2.5691e-12),
    9: (0.0, 0.000342561, -1.05609e-05, 1.65002e-07, -9.18239e-10),
    10: (0.0, 0.000232337, -1.09099e-05, 1.29889e-07, -3.99747e-10),
    19: (-0.032, -0.000126136, 2.69606e-06, -1.3935e-07, 3.13608e-09),
    20: (0.0, 0.00010301, 3.29169e-06, -1.78718e-07, 3.94998e-09),
    28: (0.0, 0.000246999, 8.12665e-07, 5.14242e-08, -1.38334e-09),
}  # fmt: skip


def rows(d8, d13, d18, d25, d28):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (-64.67, 1.25, 1.92286),  # 1
        (30.494, 1.56, None),
        (INF, 20.0, 1.834),
        (INF, 0.2, None),
        (114.464, 3.17, 1.6968),  # 5
        (-38.386, 0.2, None),
        (23.128, 3.92, 1.6935),
        (-322.036, d8, None),
        (-67.975, 1.0, 1.8061),
        (10.089, 1.37, None),  # 10
        (23.016, 0.81, 1.834),
        (10.668, 2.03, 1.92286),
        (21.335, d13, None),
        (20.258, 1.98, 1.92286),
        (-740.255, 0.5, None),  # 15
        (INF, 2.11, None),
        (-17.995, 0.85, 1.834),
        (117.465, d18, None),
        (11.657, 3.9, 1.497),
        (-15.841, 0.2, None),  # 20
        (27.564, 2.23, 1.497),
        (-40.777, 0.2, None),
        (180.998, 2.89, 1.6968),
        (-10.493, 0.7, 1.801),
        (14.866, d25, None),  # 25
        (-12.694, 0.65, 1.834),
        (41.493, 4.01, 1.58313),
        (-8.418, d28, None),
        (INF, 0.75, 1.51633),
        (INF, 0.5, None),  # 30
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7508593B2/example-9")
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
