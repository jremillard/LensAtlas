"""Projection lens, 13 elements, focal length 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.00077928, 0.0023556, -0.00020271, -5.5075e-05, 1.2166e-05, -6.1211e-07, -4.0497e-08, 4.422e-09, -2.7481e-11, -4.8156e-12),
    2: (-3.7978, 0.0013029, 0.0018275, -0.00029591, 1.598e-05, 3.5869e-08, -4.5605e-07, 6.3546e-08, 2.157e-09, -7.6402e-10, 3.2732e-11),
    17: (0.0, 0.0, 0.0075774, -0.0023579, 0.0015868, 0.00074348, -0.00051175, 0.00011326, -3.7665e-06, 0.0, 0.0),
    18: (0.0, 0.0, 0.009362, -0.00086489, 0.0027134, -0.0015879, 0.00048444, 0.00012481, -6.6366e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-17.4036, 1.7046, 1.491),  # 1
    (42.3622, 0.6088, None),
    (15.8305, 0.6818, 1.72933),
    (7.4788, 2.265, None),
    (16.0476, 0.5357, 1.74706),  # 5
    (5.8131, 3.0564, None),
    (-22.3206, 0.4383, 1.8),
    (6.1448, 2.8154, 1.63),
    (-156.36, 14.8623, None),
    (INF, 1.4611, None),  # 10
    (INF, 0.7884, None),
    (3.6638, 0.744, 1.84666),
    (11.2312, 0.5938, None),
    (-19.4262, 0.2435, 1.804),
    (2.4444, 1.934, 1.497),  # 15
    (-4.364, 0.0848, None),
    (-5.3607, 0.6575, 1.51007),
    (-7.1356, 0.181, None),
    (-35.4288, 1.2308, 1.48749),
    (-3.4104, 0.2435, 1.8061),  # 20
    (4.8418, 1.7325, 1.497),
    (-5.4376, 0.0731, None),
    (16.3831, 1.9634, 1.497),
    (-4.4049, 6.5991, None),
    (INF, 0.2557, 1.5168),  # 25
    (INF, -0.008136689, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529033B2/example-10")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
