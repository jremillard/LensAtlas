"""Zoom lens, 12 elements, 36.2 to 194.06 mm, f/4.1 to 9.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19, d25
    1: (54.27, 15.15, 0.41, 8.262838),
    2: (12.05, 14.02, 15.93, 23.95371),
    3: (0.76, 11.23, 14.14, 73.84415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    18: (0.0, 2.19e-05, 1.46e-07, -4.18e-09, 4.65e-11, -1.04e-13, 1.7e-15, -2.58e-17),
}  # fmt: skip


def rows(d4, d13, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-171.46, 1.44, 1.6968),  # 1
        (45.33, 0.19, None),
        (33.77, 5.81, 1.72825),
        (45.85, d4, None),
        (40.07, 3.37, 1.53172),  # 5
        (-283.17, 0.18, None),
        (25.52, 4.46, 1.56013),
        (314.9, 1.84, None),
        (-75.66, 7.06, 1.84666),
        (57.02, 2.58, None),  # 10
        (146.48, 4.21, 1.70154),
        (-76.87, 1.2, None),
        (INF, d13, None),
        (64.38, 4.15, 1.60729),
        (-22.04, 0.54, None),  # 15
        (-23.2, 1.21, 1.757),
        (-45.51, 2.1, None),
        (-15.1, 1.52, 1.7725),
        (-46.74, d19, None),
        (3161.51, 4.44, 1.66998),  # 20
        (-22.14, 0.16, None),
        (-89.84, 1.3, 1.834),
        (531.68, 6.04, None),
        (-15.39, 1.52, 1.62299),
        (-45.66, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5078481A/embodiment-7")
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
