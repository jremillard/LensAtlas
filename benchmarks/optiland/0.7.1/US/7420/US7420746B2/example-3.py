"""Zoom lens, 10 elements, 2.66 to 65.63 mm, f/1.85 to 4.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.13  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19, d21
    1: (0.6, 16.9, 6.2, 5.4, 1.261194),
    2: (11.66, 5.84, 3.1, 8.5, 1.270613),
    3: (16.4, 1.1, 9.39, 2.21, 1.329176),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    13: (-0.860045, -7.27199e-06, 0.0, 1.79924e-06, 0.0, -3.91808e-08),
    14: (-21.0746, 1.56572e-05, 0.0, 8.27373e-07, 0.0, -1.75531e-08),
}  # fmt: skip


def rows(d5, d11, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (25.805, 0.95, 1.92286),  # 1
        (16.574, 3.41, 1.696797),
        (-12275.062, 0.2, None),
        (15.199, 1.35, 1.882997),
        (21.967, d5, None),  # 5
        (20.561, 0.55, 1.882997),
        (3.432, 1.89, None),
        (-11.259, 0.5, 1.712995),
        (19.044, 0.5, None),
        (7.621, 1.29, 1.92286),  # 10
        (15.575, d11, None),
        (INF, 1.1, None),
        (9.622, 2.53, 1.583126),
        (-24.658, 0.49, None),
        (8.822, 0.6, 1.84666),  # 15
        (6.574, d16, None),
        (15.045, 2.68, 1.696797),
        (-5.495, 0.5, 1.84666),
        (-12.002, d19, None),
        (INF, 2.13, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7420746B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
