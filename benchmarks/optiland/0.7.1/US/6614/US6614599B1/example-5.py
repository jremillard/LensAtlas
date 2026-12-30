"""Zoom lens, 9 elements, 4.387 to 12.643 mm, f/2.42 to 4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.22  # no value depends on it

POSITIONS = {  # d7, d15
    1: (17.82, 1.0),
    2: (7.23, 5.63),
    3: (1.0, 13.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000506617, 2.08894e-10, -1.83217e-07, -2.1221e-10),
    9: (0.0, -0.000120398, -4.22111e-06, 5.21447e-07, -1.71674e-08),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (20.677, 1.1, 1.6968),  # 1
        (8.565, 3.49, None),
        (37.351, 0.95, 1.816),
        (9.087, 0.1, 1.52555),
        (7.102, 3.09, None),  # 5
        (15.013, 2.2, 1.80518),
        (78.101, d7, None),
        (INF, 0.96, None),
        (192.084, 1.47, 1.60311),
        (-12.882, 0.5, None),  # 10
        (6.097, 5.24, 1.61272),
        (-9.764, 0.5, 1.74077),
        (4.498, 2.15, None),
        (-58.594, 1.47, 1.60342),
        (-11.441, d15, None),  # 15
        (14.316, 2.75, 1.56384),
        (-18.86, 4.2, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6614599B1/example-5")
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
