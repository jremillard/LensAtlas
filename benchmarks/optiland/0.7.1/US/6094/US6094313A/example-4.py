"""Zoom lens, 6 elements, 36.0953 to 191.8467 mm, f/4.16 to 11.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d11, d13
    1: (2.397, 3.725, 15.458, 0.7206, 6.104016),
    2: (4.106, 3.8396, 14.3351, 0.77, 8.138163),
    3: (13.9912, 4.053, 7.7076, 1.5085, 25.71492),
    4: (23.2694, 4.1211, 0.777, 1.7211, 104.1294),
    5: (23.5902, 4.1261, 0.4209, 1.7256, 115.8535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.65833e-05, -1.9462e-07, -5.13473e-11, 3.89547e-13),
    4: (0.0, -5.54226e-05, -1.65789e-07, 3.92617e-10, -5.31348e-14),
    6: (0.0, -6.8108e-05, -7.8752e-07, 9.53367e-10, -2.14046e-10),
    8: (0.0, -3.10912e-05, 6.01313e-08, 8.56866e-09, 4.02819e-11),
    9: (0.0, 1.90132e-06, 4.04817e-07, 4.64082e-10, 0.0),
    10: (0.0, 2.6024e-05, -1.09329e-06, 5.61238e-09, -4.14424e-11),
    12: (0.0, -9.5524e-06, 9.07038e-07, -2.14588e-09, 5.94011e-12),
}  # fmt: skip


def rows(d4, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (44.91466, 3.0, 1.603),  # 1
        (-32.63899, 0.1, None),
        (-35.96943, 1.85, 1.6935),
        (134.90427, d4, None),
        (INF, 0.7, None),  # 5
        (17.90907, 3.0, 1.7552),
        (13.84165, d7, None),
        (483.19873, 5.304227, 1.497),
        (-11.42565, d9, None),
        (-14.69252, 2.43, 1.84666),  # 10
        (-12.69256, d11, None),
        (-13.97029, 1.65, 1.755),
        (536.05322, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094313A/example-4")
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
print(json.dumps(out))
