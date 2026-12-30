"""Zoom lens, 7 elements, 5.09 to 19.21 mm, f/2.84 to 6.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (14.24, 4.67, 3.14, 0.415645),
    2: (5.69, 10.73, 2.4, 0.398798),
    3: (1.0, 20.21, 2.8, 0.335803),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000665409, 2.19545e-05, -3.66287e-07, 2.36025e-09),
    2: (-0.463912, -0.00106486, -1.36362e-05, 1.46498e-06, -5.67865e-08),
    6: (-1.0, 0.000348355, 0.0, 0.0, 0.0),
    14: (-0.353781, 7.32041e-05, 1.44298e-05, -1.14533e-06, 2.56088e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (22.351, 1.1, 1.858),  # 1
        (4.227, 2.06, None),
        (8.491, 1.65, 1.92286),
        (17.696, d4, None),
        (INF, 0.0, None),  # 5
        (5.464, 1.39, 1.766),
        (48.725, 0.34, None),
        (6.197, 1.18, 1.51742),
        (31.379, 0.45, 1.92286),
        (4.018, 0.51, None),  # 10
        (38.236, 1.13, 1.80518),
        (-15.812, d12, None),
        (28.62, 1.54, 1.5147),
        (-21.925, d14, None),
        (INF, 0.3, 1.51678),  # 15
        (INF, 0.3, None),
        (INF, 0.5, 1.51678),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7940474B2/embodiment-1")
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
