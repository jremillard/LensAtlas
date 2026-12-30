"""Zoom lens, 8 elements, 6.62 to 32.09 mm, f/3.83 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.88, 13.63, 4.27, 3.21),
    2: (5.76, 6.8, 9.62, 3.14),
    3: (12.75, 1.53, 13.3, 2.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.089, 0.000180967, -1.6228e-07, 3.96691e-08, -7.98836e-10),
    6: (-0.296, -0.00018411, 1.36361e-07, 1.68053e-07, -1.07186e-09),
    10: (-1.073, -9.79726e-05, 1.50579e-06, 0.0, 0.0),
    11: (7.693, 0.00132858, 3.01907e-05, 2.1665e-08, 6.5441e-11),
    15: (-0.001, 4.02883e-05, 5.91976e-06, -1.61602e-07, 2.12392e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (23.457, 0.8, 1.84666),  # 1
        (14.154, 0.4, None),
        (15.271, 3.0, 1.7725),
        (-215.758, d4, None),
        (-23.097, 1.0, 1.80495),  # 5
        (5.348, 1.4, None),
        (8.58, 2.0, 1.92286),
        (18.871, d8, None),
        (INF, 0.1, None),
        (5.766, 2.45, 1.58313),  # 10
        (-10.882, 0.1, None),
        (15.328, 1.44, 1.6968),
        (-15.328, 1.22, 1.68893),
        (4.089, d14, None),
        (14.324, 2.6, 1.52542),  # 15
        (-27.378, d16, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.43, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8049970B2/example-7")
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
