"""Zoom lens, 8 elements, 2.05 to 5.34 mm, f/0.99 to 1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.1  # no value depends on it

POSITIONS = {  # d7, d8, d16, d18
    1: (13.12, 6.04, 1.0, 3.673803),
    2: (1.89, 0.99, 6.06, 3.672855),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (-1.1159056, 0.000142, 0.000176, -8.11e-05, 1.16e-05, 9.63e-07, -5.53e-07, 5.46e-08, -1.78e-09),
    10: (-45.7790884, 0.000127, 0.000373, -0.00011, 1.97e-05, 7.31e-07, -6.96e-07, 6.28e-08, -1.25e-09),
}  # fmt: skip


def rows(d7, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (33.5125, 0.78, 1.834),  # 1
        (6.3919, 1.91, None),
        (14.5281, 0.7, 1.51633),
        (6.4383, 3.1, None),
        (-14.6156, 0.7, 1.6727),  # 5
        (8.6615, 3.05, 1.92286),
        (-109.7845, d7, None),
        (INF, d8, None),
        (10.2228, 4.0, 1.58913),
        (-33.9755, 0.34, None),  # 10
        (13.6815, 3.38, 1.497),
        (-25.0959, 0.12, None),
        (30.7871, 0.7, 1.92286),
        (7.1704, 0.59, None),
        (10.6662, 3.39, 1.72916),  # 15
        (-18.4172, d16, None),
        (INF, 2.0, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7050240B2/embodiment-2")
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
