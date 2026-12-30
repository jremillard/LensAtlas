"""Zoom lens, 13 elements, 6.33 to 56.99 mm, f/3 to 3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d18, d20, d23, d25
    1: (0.7, 20.48, 1.5, 6.74, 3.0, 4.264638),
    2: (10.38, 7.67, 4.6, 6.6, 3.17, 4.270946),
    3: (19.17, 1.48, 1.98, 9.62, 0.17, 4.277314),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-169.741, -0.000157759, 1.38087e-05, -3.93944e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (35.56, 1.3, 1.80518),  # 1
        (20.807, 3.8, 1.48749),
        (-413.62, 0.1, None),
        (20.191, 2.4, 1.60311),
        (77.716, d5, None),  # 5
        (39.792, 0.7, 1.883),
        (6.059, 2.83, None),
        (-34.143, 0.6, 1.6968),
        (19.132, 0.4, None),
        (11.073, 1.7, 1.92286),  # 10
        (29.453, d11, None),
        (INF, 1.5, None),
        (11.762, 2.0, 1.6935),
        (-40.753, 3.0, None),
        (30.184, 0.6, 1.84666),  # 15
        (8.205, 0.27, 1.35217),
        (12.653, 1.7, 1.60311),
        (-21.591, d18, None),
        (-30.483, 0.7, 1.48749),
        (8.689, d20, None),  # 20
        (13.556, 3.5, 1.804),
        (-11.149, 0.6, 1.84666),
        (-39.609, d23, None),
        (INF, 1.3, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7315424B2/example-3")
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
