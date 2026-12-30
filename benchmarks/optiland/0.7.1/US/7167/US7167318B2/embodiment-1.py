"""Zoom lens, 6 elements, 2.88 to 9.95 mm, f/1.35 to 3.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

POSITIONS = {  # d6, d7, d13, d15
    1: (10.8, 9.65, 1.0, 3.863475),
    2: (1.59, 0.5, 10.15, 3.878084),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    8: (0.08925, 0.0003, -0.000547, 8.16e-05, -9.83e-06, -9.3e-07, -3.85e-08, 6.43e-08, -6.24e-09, -1.33e-10, -1.7e-11, 2.62e-12, 7.32e-13, -1.59e-13, 3.37e-15),
    9: (-3.3457779, 0.000226, 6.53e-05, 2.68e-05, 1.45e-05, -7.78e-06, 1.26e-06, -6.49e-08, -1.36e-10, -4.86e-11, -6.64e-12, 1.18e-12, 2.25e-12, -5.26e-13, 3.38e-14),
}  # fmt: skip


def rows(d6, d7, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (24.3451, 0.8, 1.804),  # 1
        (6.0668, 4.12, None),
        (-17.4277, 0.7, 1.7725),
        (19.5461, 0.8, None),
        (16.7653, 2.2, 1.84666),  # 5
        (-584.5234, d6, None),
        (INF, d7, None),
        (7.4627, 4.68, 1.6935),
        (-31.7372, 0.86, None),
        (14.1313, 0.65, 1.92286),  # 10
        (5.9827, 0.89, None),
        (10.3454, 2.86, 1.62299),
        (-24.8939, d13, None),
        (INF, 4.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7167318B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
