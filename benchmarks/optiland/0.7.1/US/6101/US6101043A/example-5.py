"""Zoom lens, 11 elements, 5.1 to 48.8 mm, f/2.4 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.5, 17.892, 7.976, 1.311, 2.299997),
    2: (11.37, 7.023, 4.481, 4.806, 2.293457),
    3: (17.892, 0.5, 0.2, 9.087, 2.310944),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00054279, -1.5745e-05, 3.3159e-07, 0.0),
    10: (0.0, 0.00030792, -7.6564e-06, -4.2745e-08, 7.6414e-09),
    12: (0.0, -9.6656e-05, 1.9736e-05, -1.9467e-06, 7.4168e-08),
    14: (0.0, -1.5998e-05, 1.4448e-05, -1.2448e-06, 4.5183e-08),
    17: (0.0, 0.00016025, -2.6009e-05, -3.5539e-07, 0.0),
    18: (0.0, 0.0015014, 5.7682e-06, 1.5747e-06, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (53.056, 0.8, 1.84666),  # 1
        (27.61, 4.29, 1.72579),
        (-748.094, 0.1, None),
        (20.898, 2.42, 1.4931),
        (47.005, d5, None),  # 5
        (21.952, 0.65, 1.7725),
        (7.817, 5.5, None),
        (-9.045, 0.7, 1.7725),
        (9.919, 1.784, 1.84666),
        (-53.111, d10, None),  # 10
        (INF, 0.5, None),
        (12.961, 1.642, 1.7545),
        (-90.941, 0.6, 1.84666),
        (30.925, d14, None),
        (6.17, 4.342, 1.54762),  # 15
        (-20.156, 0.1, None),
        (78.855, 1.154, 1.84879),
        (8.123, 0.231, None),
        (5.787, 3.589, 1.48749),
        (6.522, d20, None),  # 20
        (INF, 3.4, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101043A/example-5")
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
