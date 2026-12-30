"""Zoom lens, 13 elements, 18.6 to 44.95 mm, f/3.59 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.93  # no value depends on it

POSITIONS = {  # d9, d11, d13, d22, d24
    1: (20.69, 1.82, 3.36, 3.4, 35.537808),
    2: (12.99, 2.36, 2.82, 2.75, 41.912268),
    3: (1.59, 3.65, 1.54, 1.3, 66.630111),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (0.0, -4.18951e-05, 1.10198e-08, -3.16464e-09, 8.52289e-11, -7.29854e-13),
}  # fmt: skip


def rows(d9, d11, d13, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (60.472, 4.77, 1.60311),  # 1
        (285.137, 0.9, None),
        (32.155, 1.45, 1.83481),
        (16.775, 8.0, None),
        (-81.988, 1.2, 1.7725),  # 5
        (20.229, 4.57, None),
        (25.856, 4.72, 1.80518),
        (1057.92, 1.1, 1.804),
        (60.963, d9, None),
        (84.795, 2.04, 1.60311),  # 10
        (-29.075, d11, None),
        (-28.863, 0.7, 1.834),
        (140.037, d13, None),
        (26.627, 2.86, 1.63854),
        (-88.843, 1.26, None),  # 15
        (INF, 2.0, None),
        (22.681, 3.77, 1.60311),
        (-42.787, 0.75, 1.85026),
        (-442.053, 2.83, None),
        (-34.449, 0.7, 1.7495),  # 20
        (22.95, 1.71, 1.84666),
        (32.982, d22, None),
        (125.415, 3.41, 1.58313),
        (-21.604, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715094B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
