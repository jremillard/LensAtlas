"""Zoom lens, 6 elements, 28.32 to 90.13 mm, f/3.61 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9, d11, d13
    1: (8.34, 3.65, 3.75, 0.88, 16.3, 6.482234),
    2: (4.27, 10.67, 7.05, 5.28, 4.47, 35.911518),
    3: (1.59, 0.82, 7.78, 7.36, 3.27, 62.717095),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.5012, -5.015e-07, 2.129e-08, 9.775e-13),
    4: (1.09, -1.301e-06, -2.099e-08, -3.339e-10),
    5: (0.006031, -1.005e-05, 1.109e-07, -2.227e-09),
    8: (6.733, 4.456e-06, 2.597e-07, 3.168e-08),
    11: (-1.15, -2.883e-05, -3.543e-08, 3.957e-10),
    12: (-0.2731, 1.062e-05, -1.954e-08, 2.997e-11),
}  # fmt: skip


def rows(d2, d4, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (102.6, 1.3, 1.49699),  # 1
        (31.0, d2, None),
        (220.75, 1.6, 1.48749),
        (46.13, d4, None),
        (11.73, 2.8, 1.51633),  # 5
        (127.74, d6, None),
        (INF, 1.35, None),
        (-19.05, 2.8, 1.80518),
        (-73.28, d9, None),
        (956.98, 4.5, 1.77249),  # 10
        (-16.14, d11, None),
        (-15.53, 1.8, 1.63999),
        (-196.08, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-60")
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
