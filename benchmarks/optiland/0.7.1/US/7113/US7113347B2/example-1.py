"""Zoom lens, 8 elements, 1 to 1.99 mm, f/2.9 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (1.88, 0.77, 0.6, 0.231329),
    2: (0.8, 1.43, 0.58, 0.225215),
    3: (0.41, 2.34, 0.32, 0.218472),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.123832, -0.0229538, -0.245611, 0.331822, -0.296505),
    8: (0.0, -0.057978, -0.0108652, 0.0234725, 0.263031, 0.0),
    15: (0.0, 0.000591674, -0.0506821, 0.287149, -0.594448, 0.455368),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (7.468, 0.21, 1.6747),  # 1
        (0.993, 0.21, None),
        (2.407, 0.1, 1.72825),
        (1.188, 0.19, None),
        (1.486, 0.32, 1.84666),  # 5
        (5.074, d6, None),
        (INF, 0.0, None),
        (0.981, 0.38, 1.6935),
        (-4.331, 0.04, None),
        (-1.864, 0.14, 1.51633),  # 10
        (0.906, 0.13, None),
        (17.071, 0.08, 1.84666),
        (0.966, 0.35, 1.772499),
        (-1.646, d14, None),
        (2.41, 0.25, 1.58313),  # 15
        (-38.921, d16, None),
        (INF, 0.43, 1.54427),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7113347B2/example-1")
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
