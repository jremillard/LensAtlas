"""Zoom lens, 11 elements, 6.46 to 31 mm, f/3.57 to 4.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d23
    1: (1.0, 6.69, 10.54, 9.83, 1.8),
    2: (8.55, 3.81, 4.01, 6.66, 6.83),
    3: (16.21, 1.0, 1.0, 7.54, 4.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.936, 3.24925e-05, 4.62074e-09, 1.55496e-09, -7.19302e-11),
    8: (-0.67, -0.000237774, 7.13029e-07, -2.82712e-07, 1.56507e-08),
    15: (-0.413, -4.12802e-05, -2.89356e-07, -2.10358e-07, 0.0),
    16: (0.0, 0.000111835, -1.08237e-06, -3.07602e-07, 3.63304e-09),
}  # fmt: skip


def rows(d6, d11, d14, d19, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (78.483, 1.0, 1.84666),  # 1
        (18.069, 1.8, None),
        (INF, 9.0, 1.834),
        (INF, 0.1, None),
        (31.063, 2.8, 1.72916),  # 5
        (-17.895, d6, None),
        (-18.058, 0.8, 1.8061),
        (5.817, 0.81, None),
        (11.223, 0.97, 1.497),
        (7.232, 1.6, 1.84666),  # 10
        (14.472, d11, None),
        (INF, 0.5, None),
        (14.817, 1.29, 1.84666),
        (30.226, d14, None),
        (9.698, 2.16, 1.58313),  # 15
        (-23.279, 0.81, None),
        (20.426, 1.87, 1.497),
        (-14.642, 1.0, 1.80518),
        (21.707, d19, None),
        (12.713, 2.37, 1.497),  # 20
        (-11.49, 0.5, None),
        (-7.663, 0.95, 1.804),
        (-20.161, d23, None),
        (INF, 0.76, 1.54771),
        (INF, 0.55, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7154680B2/example-3")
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
