"""Zoom lens, 11 elements, 28.8 to 102.4 mm, f/4.3 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d15, d21
    1: (13.1, 2.5, 2.53, 6.39, 7.218555),
    2: (9.37, 5.69, 1.38, 2.56, 25.25909),
    3: (0.79, 8.93, 0.76, 0.78, 51.40473),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.6, -0.000107, -8.17e-07, -1.35e-08),
    14: (1.27, 1.56e-05, 1.44e-07, 1.18e-09),
}  # fmt: skip


def rows(d5, d9, d13, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-357.21, 2.5, 1.51741),  # 1
        (-55.11, 0.7, None),
        (-36.84, 1.2, 1.77249),
        (32.93, 2.8, 1.84666),
        (400.74, d5, None),  # 5
        (19.18, 1.0, 1.84666),
        (12.66, 3.7, 1.48749),
        (-31.67, 0.8, None),
        (INF, d9, None),
        (-23.72, 1.0, 1.80518),  # 10
        (-48.78, 0.18, None),
        (-33.17, 7.3, 1.65844),
        (-11.89, d13, None),
        (-19.99, 2.5, 1.58312),
        (-15.94, d15, None),  # 15
        (-34.31, 2.9, 1.76182),
        (-18.06, 0.39, None),
        (-26.91, 1.3, 1.8348),
        (-140.63, 4.84, None),
        (-13.09, 1.5, 1.71299),  # 20
        (882.45, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-25")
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
