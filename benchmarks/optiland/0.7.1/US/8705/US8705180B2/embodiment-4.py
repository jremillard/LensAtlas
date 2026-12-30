"""Zoom lens, 11 elements, 16.195 to 45.75 mm, f/3.63 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.81  # no value depends on it

POSITIONS = {  # d3, d9, d11, d17, d21, d25
    1: (0.44, 2.92021, 16.99152, 5.50038, 26.57554, 0.500006),
    2: (3.12474, 3.87145, 7.10888, 2.77435, 38.89238, 0.500008),
    3: (13.6465, 4.13333, 2.6, 1.65, 48.19625, 0.500004),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.62797e-05, 2.15039e-07, 1.25881e-09, -3.37339e-11, -5.96466e-14),
    7: (0.0, -6.94415e-05, 2.98647e-07, -1.81245e-09, -2.26671e-11, 0.0),
    13: (0.0, -1.84404e-05, -9.86481e-08, 1.21421e-09, -2.38227e-11, 0.0),
    14: (0.0, 9.50545e-06, 8.22895e-08, -9.41319e-10, -1.57178e-11, 0.0),
    18: (-4.00213, 5.35275e-06, -6.14576e-08, -3.35757e-09, 3.63892e-11, 0.0),
    19: (-0.0203, 4.11207e-05, 6.45731e-08, -4.12993e-09, 4.1149e-11, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d17, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (33.0463, 1.3, 1.84666),  # 1
        (24.61909, 5.03061, 1.6968),
        (136.0867, d3, None),
        (66.82379, 0.97, 2.001),
        (10.1362, 6.58248, None),  # 5
        (-27.0814, 0.8, 1.6935),
        (42.28382, 0.1, None),
        (36.12687, 4.06747, 1.84666),
        (-23.91703, d9, None),
        (-19.22723, 0.8, 1.603),  # 10
        (-40.79376, d11, None),
        (INF, 1.45, None),
        (15.53437, 3.73586, 1.51633),
        (-28.31772, 0.1, None),
        (26.51545, 3.96987, 1.53172),  # 15
        (-16.08335, 1.45, 1.834),
        (21.49926, d17, None),
        (18.61811, 5.28649, 1.58913),
        (-19.32644, 0.1, None),
        (50.34422, 0.82401, 1.90366),  # 20
        (15.67976, d21, None),
        (INF, 0.7, 1.5377),
        (INF, 1.5, None),
        (INF, 0.7, 1.5),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8705180B2/embodiment-4")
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
