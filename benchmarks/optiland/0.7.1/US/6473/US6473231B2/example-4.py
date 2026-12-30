"""Zoom lens, 12 elements, 1 to 9.75 mm, f/1.85 to 2.43. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d17, d22
    1: (0.14, 2.77, 1.69, 0.5417125),
    2: (2.15, 0.76, 1.09, 1.137846),
    3: (2.72, 0.19, 1.94, 0.3135726),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.01847, -0.02316, 0.001045, -0.004875, 0.0),
    16: (9.862, -0.01198, -0.001155, -0.002915, 0.005173),
    18: (-1.754, 0.006556, -0.005764, 0.01252, -0.00369),
}  # fmt: skip


def rows(d5, d10, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (13.432, 0.18, 1.84666),  # 1
        (4.279, 1.21, 1.71299),
        (-16.292, 0.04, None),
        (3.174, 0.6, 1.77249),
        (6.374, d5, None),  # 5
        (4.59, 0.14, 1.88299),
        (1.088, 0.56, None),
        (-1.302, 0.12, 1.717),
        (1.618, 0.44, 1.84666),
        (-7.312, d10, None),  # 10
        (INF, 0.31, None),
        (1.614, 0.45, 1.58312),
        (23.575, 0.02, None),
        (2.006, 0.14, 1.84666),
        (1.372, 0.43, None),  # 15
        (5.106, 0.26, 1.58312),
        (-21.356, d17, None),
        (2.762, 0.64, 1.58312),
        (-1.484, 0.12, 1.84666),
        (-2.909, 0.71, None),  # 20
        (INF, 0.88, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473231B2/example-4")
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
