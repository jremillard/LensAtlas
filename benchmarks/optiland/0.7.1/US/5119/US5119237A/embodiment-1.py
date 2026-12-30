"""Zoom lens, 10 elements, 9.27 to 52.38 mm, f/1.6 to 2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d15, d24
    1: (1.0, 17.288, 14.721, 6.989, 1.32825),
    2: (12.572, 5.716, 10.956, 10.754, 1.328074),
    3: (17.288, 1.0, 1.8, 19.91, 1.328138),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.1861e-06, 5.4698e-07, -1.8471e-09),
    15: (0.0, 4.221e-05, -7.4263e-07, 2.978e-09),
}  # fmt: skip


def rows(d4, d9, d10, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (35.2029, 1.5, 1.84666),  # 1
        (20.7986, 0.12, None),
        (21.2435, 6.0, 1.713),
        (-221.6437, d4, None),
        (76.6514, 0.9, 1.72),  # 5
        (12.9184, 3.3, None),
        (-15.3139, 0.8, 1.56873),
        (19.6755, 2.5, 1.84666),
        (109.6155, d9, None),
        (INF, d10, None),  # 10
        (27.0683, 2.6, 1.6968),
        (-1184.3507, 0.2, None),
        (26.1745, 1.0, 1.80518),
        (15.6653, 7.0, 1.60311),
        (-30.7946, d15, None),  # 15
        (37.3383, 1.0, 1.80518),
        (10.6186, 1.6, None),
        (22.8778, 3.5, 1.6968),
        (-27.9936, 2.9, None),
        (INF, 1.6, 1.51633),  # 20
        (INF, 4.4, 1.54771),
        (INF, 2.6, None),
        (INF, 0.6, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5119237A/embodiment-1")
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
