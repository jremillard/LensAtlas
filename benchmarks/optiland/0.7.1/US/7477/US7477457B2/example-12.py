"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.09 to 4.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.73, 10.77, 2.74, 2.8),
    2: (3.64, 3.56, 9.08, 3.03),
    3: (13.26, 0.77, 10.02, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000202227, -8.03922e-06, 1.51641e-07, -1.06462e-09),
    6: (0.0, 3.98938e-05, 1.96692e-05, -1.68354e-06, 2.76679e-08),
    9: (-0.063, 2.07247e-05, -3.77371e-06, 2.63786e-07, 0.0),
    10: (-0.897, -0.000219314, -5.31018e-06, 3.15789e-07, 0.0),
    12: (0.0, -0.000935871, -1.13973e-05, -7.24228e-07, 1.19444e-07),
    13: (0.0, 0.000483658, -9.01954e-06, 1.55326e-07, 4.11169e-08),
    17: (0.0, 8.51281e-06, 9.83773e-06, -3.17684e-07, 5.22025e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (20.035, 0.8, 1.92286),  # 1
        (15.388, 0.21, None),
        (16.987, 3.1, 1.76802),
        (322.739, d4, None),
        (-67.042, 0.82, 1.883),  # 5
        (6.104, 2.63, None),
        (-553.055, 2.02, 2.0017),
        (-14.11, 0.17, None),
        (-11.468, 0.67, 1.816),
        (-48.428, d10, None),  # 10
        (INF, 0.1, None),
        (5.592, 2.7, 1.58913),
        (-10.777, 0.1, None),
        (5.381, 1.39, 1.59201),
        (13.633, 0.8, 2.00069),  # 15
        (3.428, d16, None),
        (21.377, 2.07, 1.7433),
        (-23.467, d18, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.36, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477457B2/example-12")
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
