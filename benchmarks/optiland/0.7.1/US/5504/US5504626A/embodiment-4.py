"""Zoom lens, 11 elements, 29 to 106.1 mm, f/4.6 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13, d17, d21
    1: (23.2397, 24.3143, 2.8, 17.5596, 38.52073),
    2: (5.0, 11.3913, 6.6779, 9.7043, 58.531348),
    3: (1.3, 0.9789, 11.6965, 1.8, 93.2101),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 1.7357e-05, 5.7162e-08, -4.3206e-10, 6.8099e-12, -3.6933e-14),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (128.299, 2.2, 1.7432),  # 1
        (26.7779, 7.129, None),
        (-528.9392, 1.85, 1.757),
        (45.9331, 0.15, None),
        (36.1113, 4.5, 1.84666),  # 5
        (129.7053, d6, None),
        (113.0451, 1.9, 1.48749),
        (59.0568, d8, None),
        (46.8154, 1.5, 1.84666),
        (21.9319, 6.55, 1.713),  # 10
        (-84.4078, 0.15, None),
        (24.5421, 4.8, 1.48749),
        (374.482, d13, None),
        (INF, 1.1, None),
        (-108.0777, 3.5, 1.80518),  # 15
        (-18.5338, 1.4, 1.762),
        (41.3196, d17, None),
        (99.4556, 4.0, 1.53996),
        (-36.5275, 0.15, None),
        (-66.4615, 1.6, 1.80518),  # 20
        (50048.7656, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504626A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
