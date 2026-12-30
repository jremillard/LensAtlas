"""Zoom lens, 13 elements, 35 to 110 mm, f/3.7 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d10, d19, d23
    1: (5.67, 0.94, 1.75, 16.96, 5.447928),
    2: (3.16, 3.45, 18.58, 8.39, 19.421336),
    3: (0.9, 5.71, 21.9, 2.47, 51.564012),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.888, 1.21e-05, 1.06e-07, -1.47e-09),
    22: (0.0, 8.13e-06, 2.25e-08, -1.09e-11),
}  # fmt: skip


def rows(d5, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-112.16, 1.3, 1.804),  # 1
        (139.61, 0.41, None),
        (163.84, 3.0, 1.80518),
        (-107.84, 1.1, 1.66998),
        (76.56, d5, None),  # 5
        (36.05, 1.0, 1.84666),
        (25.55, 3.8, 1.48749),
        (-389.95, d8, None),
        (45.54, 3.2, 1.56873),
        (-160.77, d10, None),  # 10
        (INF, 1.3, None),
        (-20.88, 0.87, 1.64769),
        (-233.98, 2.0, None),
        (-159.29, 0.78, 1.48749),
        (46.64, 2.1, 1.84666),  # 15
        (-49.54, 5.6, None),
        (35.02, 1.1, 1.84666),
        (14.7, 5.5, 1.58313),
        (-28.48, d19, None),
        (-19.9, 3.5, 1.84666),  # 20
        (-17.24, 4.5, None),
        (-16.95, 1.5, 1.7725),
        (483.96, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-3")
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
