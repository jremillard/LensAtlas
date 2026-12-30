"""Zoom lens, 5 elements, 3.4 to 10 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d16
    1: (0.8, 15.8184, 5.2207, 2.0878, 0.992661),
    2: (9.5435, 7.0749, 3.9766, 3.3319, 0.992605),
    3: (14.8684, 1.75, 1.75, 5.5585, 0.992506),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00032937, -3.0442e-06, -2.266e-07, -2.1155e-09, -2.248e-10),
    8: (0.0, -0.00098685, -3.195e-05, -1.7116e-06, 8.3682e-07, -3.2465e-08),
    9: (0.0, 0.0029144, -0.00010956, -8.7201e-07, 1.9909e-06, -4.501e-09),
}  # fmt: skip


def rows(d2, d6, d7, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (61.1017, 2.2, 1.60311),  # 1
        (-282.226, d2, None),
        (15.8672, 0.8, 1.7725),
        (4.3492, 4.43, None),
        (-15.8348, 2.47, 1.80518),  # 5
        (-14.0815, d6, None),
        (INF, d7, None),
        (4.6922, 3.6, 1.6779),
        (-8.1322, 0.15, None),
        (13.9633, 0.7, 1.84666),  # 10
        (3.7871, d11, None),
        (INF, 2.9, 1.51633),
        (INF, 1.6, 1.617),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5570234A/embodiment-4")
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
