"""Zoom lens, 6 elements, 30 to 94.65 mm, f/3.27 to 10. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6, d9, d11, d13
    1: (5.91, 2.0, 2.39, 2.19, 14.07, 5.20788),
    2: (2.13, 8.04, 4.34, 4.78, 6.31, 20.771691),
    3: (1.51, 0.98, 1.49, 10.9, 2.57, 63.003426),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-2.125, 2.249e-05, 2.949e-08, 6.979e-10),
    3: (0.8158, -8.155e-06, 3.714e-09, 6.233e-10),
    5: (-4.506, -3.222e-06, 2.563e-07, -1.031e-08),
    8: (34.52, 0.0001358, 1.63e-07, 7.988e-08),
    10: (-16.05, -1.283e-06, -3.407e-07, 2.543e-10),
    11: (-7.763, -4.113e-05, -1.022e-08, -1.826e-09),
    12: (-1.626, 4.315e-05, -3.382e-07, 6.583e-10),
}  # fmt: skip


def rows(d2, d4, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (68.48, 1.6, 1.53171),  # 1
        (26.02, d2, None),
        (22.41, 3.5, 1.603),
        (-166.95, d4, None),
        (35.84, 2.5, 1.51822),  # 5
        (23.94, d6, None),
        (INF, 3.9, None),
        (-35.74, 2.0, 1.76182),
        (-77.77, d9, None),
        (58.7, 4.5, 1.72915),  # 10
        (-21.35, d11, None),
        (-18.13, 1.8, 1.69679),
        (155.55, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-61")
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
