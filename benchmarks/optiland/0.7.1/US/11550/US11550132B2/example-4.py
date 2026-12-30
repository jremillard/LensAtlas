"""Projection zoom lens, 10 elements, 5.8 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d18
    1: (3.07,),
    2: (3.03,),
    3: (3.11,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.5511e-05, -7.4822e-08, 4.5157e-11, 0.0),
    2: (0.0, 2.3257e-05, 3.321e-07, -9.7939e-10, 0.0),
    5: (0.0, 0.00021301, -6.4287e-07, 1.2866e-10, 1.2352e-13),
    6: (-1.0, 0.00026592, -5.9629e-07, 2.0815e-09, -3.9673e-11),
    12: (-1.0, -0.00012795, -1.8897e-07, -2.5335e-08, 2.3883e-11),
    13: (-0.3517, 5.7043e-06, -5.7737e-07, -4.177e-09, -1.6847e-10),
}  # fmt: skip


def rows(d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (152.62, 2.4, 1.53116),  # 1
        (18.617, 11.57, None),
        (40.907, 1.8, 1.7552),
        (13.318, 6.45, None),
        (-79.843, 2.0, 1.53116),  # 5
        (63.354, 9.56, None),
        (63.155, 4.0, 1.69895),
        (-11.513, 1.2, 1.744),
        (8.742, 5.5, 1.71736),
        (-36.779, 1.8, None),  # 10
        (INF, 7.0, None),
        (-76.392, 3.02, 1.58913),
        (-12.149, 0.2, None),
        (-20.654, 1.3, 1.84666),
        (23.702, 5.97, 1.497),  # 15
        (-17.014, 0.2, None),
        (58.689, 7.03, 1.48749),
        (-17.508, d18, None),
        (INF, 23.0, 1.51633),
        (INF, 3.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11550132B2/example-4")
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
