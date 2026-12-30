"""Zoom lens, 6 elements, 39.3 to 116.4 mm, f/3.62 to 9.78. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d13
    1: (1.5, 13.26, 8.949786),
    2: (6.178, 8.583, 20.73066),
    3: (12.686, 2.074, 65.9727),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -9.7544e-05, 0.0, -1.0716e-06, 0.0, 1.0311e-09, 0.0, 6.6101e-11, 0.0, -1.5569e-12, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -8.9731e-05, 0.0, -1.7068e-06, 0.0, 2.3481e-08, 0.0, -2.1301e-10, 0.0, -1.6296e-12, 0.0, 6.5829e-16, 0.0, 5.8947e-17),
    10: (0.0, -0.00048875, 0.00024712, -4.155e-05, 4.5239e-06, 7.9939e-08, -4.4781e-08, -4.2511e-10, 3.377e-10, 7.9128e-12, -2.0467e-12, 6.0303e-16, 6.4064e-16, 1.0109e-16, 1.1619e-17),
    11: (0.0, -0.00046929, 0.00013287, -1.2024e-05, -2.6548e-07, 4.0398e-08, 4.1554e-08, -6.7388e-09, 1.191e-10, 3.0611e-11, -1.548e-12, -1.5678e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-17.326, 1.5, 1.834),  # 1
        (-30.899, 1.0, None),
        (1052.587, 2.0, 1.5168),
        (-20.348, d4, None),
        (19.265, 2.5, 1.84666),  # 5
        (16.277, 4.705, None),
        (209.666, 4.9, 1.5168),
        (-16.618, 2.2, None),
        (INF, d9, None),
        (-40.629, 2.5, 1.5834),  # 10
        (-21.069, 3.125, None),
        (-12.17, 1.0, 1.801),
        (-112.448, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528429A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
