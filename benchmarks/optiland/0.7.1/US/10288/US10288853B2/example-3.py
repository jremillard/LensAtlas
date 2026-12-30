"""Zoom lens, 13 elements, 5.24 to 14.97 mm, f/1.87 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d11, d19, d21
    1: (1.29, 10.284, 7.718, 2.834, 3.22),
    2: (7.506, 4.068, 5.23, 3.465, 5.074),
    3: (9.574, 2.0, 0.5, 4.677, 8.592),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.00017935, 1.2316e-05, -2.6493e-07, 2.9737e-09, -1.2695e-11),
    6: (-2.2327, 0.00039646, 2.0318e-06, 5.1209e-07, -1.9299e-08, 3.1064e-10),
    12: (0.09123, 4.1195e-05, 1.5309e-05, 4.5009e-07, -3.5413e-08, 2.7102e-10),
    13: (-187.92, 0.00044804, 5.0434e-05, -6.7498e-07, -1.5747e-08, -1.6892e-10),
    14: (-2.3777, 9.8001e-05, 4.1911e-05, -2.0121e-06, 4.2749e-08, -4.0585e-10),
    22: (0.0, 0.00020959, -3.7518e-05, -1.3079e-07, 5.5583e-08, -2.0007e-09),
    23: (0.0, 0.00052769, -8.0842e-05, 1.3756e-06, -1.9456e-09, -4.5391e-10),
}  # fmt: skip


def rows(d4, d10, d11, d19, d21):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (21.306, 0.9, 1.80518),  # 1
        (16.259, 0.01, 1.5141),
        (16.259, 3.837, 1.7725),
        (38.476, d4, None),
        (1000.017, 0.833, 1.7725),  # 5
        (6.619, 5.17, None),
        (-7.102, 0.6, 1.64831),
        (-12.061, 0.1, None),
        (2053.875, 1.521, 1.94595),
        (-28.676, d10, None),  # 10
        (INF, d11, None),
        (12.322, 1.689, 1.80139),
        (103.848, 0.468, None),
        (13.752, 0.8, 1.68893),
        (7.575, 0.01, 1.5141),  # 15
        (7.575, 3.766, 1.497),
        (-9.762, 0.15, None),
        (17.657, 0.6, 1.7552),
        (6.634, d19, None),
        (23.696, 1.44, 1.497),  # 20
        (-40.005, d21, None),
        (117.891, 2.0, 1.53048),
        (INF, 1.5, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10288853B2/example-3")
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
