"""Zoom lens, 12 elements, 1 to 7.6 mm, f/1.65 to 2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d23
    1: (0.18, 2.8, 0.97, 1.217876),
    2: (2.21, 0.78, 0.44, 1.743212),
    3: (2.78, 0.21, 0.97, 1.210465),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.01715, 0.003506, 3.715e-05),
}  # fmt: skip


def rows(d5, d10, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (7.446, 0.138, 1.80518),  # 1
        (3.672, 0.574, 1.51633),
        (-13.78, 0.037, None),
        (3.219, 0.416, 1.60311),
        (11.755, d5, None),  # 5
        (4.976, 0.111, 1.6968),
        (1.101, 0.423, None),
        (-1.492, 0.111, 1.6968),
        (1.442, 0.259, 1.84666),
        (129.653, d10, None),  # 10
        (INF, 0.2, None),
        (2.25, 0.463, 1.60311),
        (-3.189, 0.064, None),
        (-2.292, 0.111, 1.80518),
        (-6.099, d15, None),  # 15
        (4.707, 0.12, 1.84666),
        (2.436, 0.168, None),
        (17602.765, 0.287, 1.60311),
        (-2.688, 0.027, None),
        (2.698, 0.351, 1.51633),  # 20
        (-5.82, 0.74, None),
        (INF, 0.74, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5341243A/example-3")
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
