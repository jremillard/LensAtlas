"""Zoom lens, 10 elements, 1 to 11.73 mm, f/1.75 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d21
    1: (0.25, 4.87, 1.35, 1.091224),
    2: (3.97, 1.14, 0.6, 1.83822),
    3: (5.02, 0.09, 1.41, 1.036547),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.7771, -0.006879, 0.0009412, -0.0002519),
}  # fmt: skip


def rows(d5, d11, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (12.151, 0.32, 1.84666),  # 1
        (6.22, 1.45, 1.603112),
        (-55.183, 0.05, None),
        (5.339, 0.76, 1.712995),
        (13.776, d5, None),  # 5
        (8.992, 0.15, 1.882997),
        (1.59, 0.66, None),
        (-2.941, 0.15, 1.772499),
        (2.718, 0.21, None),
        (3.382, 0.45, 1.84666),  # 10
        (-11.996, d11, None),
        (INF, 0.77, None),
        (3.619, 0.95, 1.603112),
        (-5.387, 0.14, None),
        (-2.701, 0.25, 1.804),  # 15
        (-3.311, d16, None),
        (3.079, 0.17, 1.84666),
        (1.463, 1.0, 1.583126),
        (-5.164, 0.75, None),
        (INF, 0.87, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5712733A/example-6")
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
