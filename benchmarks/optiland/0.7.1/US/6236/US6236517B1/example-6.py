"""Zoom lens, 10 elements, 28.86 to 101.39 mm, f/4.33 to 9.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d11, d13, d18
    1: (2.58, 8.1, 3.19, 3.31, 7.73, 5.760924),
    2: (2.02, 5.59, 5.94, 5.68, 2.31, 26.26784),
    3: (2.92, 0.99, 6.94, 7.36, 0.99, 57.04999),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.2482, -1.87e-05, -4.346e-08, -2.257e-10),
    10: (4.04329, -6.21e-05, -2.925e-07, -8.844e-09),
    13: (-2.81235, -8.961e-05, 2.35e-07, -6.17e-10),
}  # fmt: skip


def rows(d2, d4, d8, d11, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (53.81, 2.4, 1.84665),  # 1
        (1346.34, d2, None),
        (-48.28, 1.2, 1.6779),
        (20.69, d4, None),
        (14.96, 1.8, 1.80609),  # 5
        (17.37, 3.3, 1.58913),
        (-20.02, 1.0, 1.84665),
        (-48.6, d8, None),
        (INF, 2.0, None),
        (-20.16, 1.2, 1.80518),  # 10
        (-63.02, d11, None),
        (283.18, 4.9, 1.73077),
        (-14.5, d13, None),
        (-86.38, 1.2, 1.77249),
        (69.98, 2.2, 1.69894),  # 15
        (86.43, 6.47, None),
        (-27.85, 1.5, 1.74319),
        (-4518.62, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236517B1/example-6")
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
