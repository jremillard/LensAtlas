"""Zoom lens, 12 elements, 4.65 to 21.39 mm, f/2.8 to 4.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d12, d21, d23, d27
    1: (1.787, 20.132, 0.586, 2.641, 2.069, 1.19102),
    2: (2.959, 6.055, 7.312, 9.825, 1.065, 1.19166),
    3: (1.2, 0.7, 0.715, 24.0, 0.6, 1.201559),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.0019404962, -7.2306807e-05, 1.7014805e-06, -1.8473122e-08),
    6: (0.0, 0.0017248932, -6.7033494e-05, 1.4953168e-06, -1.5314923e-08),
    12: (0.0, 0.00012962356, -6.4502263e-07, 5.7374965e-08, 0.0),
    22: (0.0, 0.0014398755, -0.0003487604, 3.9600244e-05, -1.8945983e-06),
    23: (0.0, 0.0031105119, -0.00010368421, 9.2555931e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (31.684, 0.9, 1.7545),  # 1
        (8.835, 2.5, None),
        (INF, 9.8, 1.84666),
        (INF, d4, None),
        (-11.414, 1.2, 1.522),  # 5
        (18.668, 0.92, None),
        (14.124, 1.5, 1.80518),
        (89.378, d8, None),
        (15.76, 2.27, 1.7545),
        (-18.349, 0.35, None),  # 10
        (-31.434, 0.8, 1.84506),
        (58.279, d12, None),
        (INF, 0.722, None),
        (7.07, 3.262, 1.7545),
        (-68.783, 0.01, 1.514),  # 15
        (-68.783, 0.8, 1.8075),
        (5.297, 1.121, None),
        (8.058, 0.9, 1.8042),
        (4.975, 0.01, 1.514),
        (4.975, 2.275, 1.54072),  # 20
        (55.131, d21, None),
        (-5.314, 2.0, 1.522),
        (-4.081, d23, None),
        (INF, 1.667, 1.5168),
        (INF, 0.556, None),  # 25
        (INF, 0.833, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7408583B2/example-4")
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
