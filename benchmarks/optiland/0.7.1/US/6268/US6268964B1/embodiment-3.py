"""Zoom lens, 8 elements, 5.6 to 14.75 mm, f/2.8 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.28  # no value depends on it

POSITIONS = {  # d6, d7, d14, d18
    1: (11.379, 10.246, 0.2, 2.57989e-05),
    2: (8.038, 9.218, 1.228, 0.0003696243),
    3: (5.862, 8.19, 2.255, 0.001136597),
    4: (4.439, 7.163, 3.282, 0.001465083),
    5: (2.991, 5.108, 5.338, 0.001050018),
    6: (2.991, 0.998, 9.448, 0.002332709),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 6.085e-05, 4.954e-07, 9.721e-09),
    13: (0.0, -0.0007024, -8.844e-06, -3.487e-07),
}  # fmt: skip


def rows(d6, d7, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (12.356, 1.3, 1.6691),  # 1
        (6.25, 4.622, None),
        (-70.102, 1.1, 1.72),
        (12.351, 1.328, None),
        (11.946, 2.2, 1.80518),  # 5
        (34.386, d6, None),
        (INF, d7, None),
        (8.937, 2.341, 1.58913),
        (109.84, 0.582, None),
        (9.247, 3.0, 1.48749),  # 10
        (-26.849, 1.2, 1.80518),
        (14.316, 1.635, None),
        (19.132, 2.0, 1.6691),
        (62.488, d14, None),
        (15.87, 2.5, 1.74077),  # 15
        (16.617, 4.001, None),
        (INF, 5.0, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6268964B1/embodiment-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
print(json.dumps(out))
