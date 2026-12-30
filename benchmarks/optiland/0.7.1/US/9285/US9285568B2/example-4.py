"""Miniature camera lens, 6 elements, 3.707 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    4: (0.0, 0.0, 0.077948, 0.0, -0.037785, 0.0, -0.0117689, 0.0, 0.00903224, 0.0, 0.0),
    5: (0.0, 0.0, 0.0877678, 0.0, -0.213554, 0.0, 0.0748617, 0.0, -0.0997996, 0.0, 0.128218),
    6: (13.014, 0.0358061, -0.0802881, -0.134255, 0.712303, -1.54372, 1.24896, -0.45037, 0.167867, 0.0, 0.0),
    7: (0.0, 0.0093581, 0.00238979, 0.0282698, -0.0246342, -0.00477219, 0.0628359, -0.0888808, 0.0797601, 0.0, 0.0),
    8: (23.746, -0.0223484, -0.0225735, -0.0911016, 0.117035, 0.069786, -0.279319, 0.268061, -0.0982551, 0.0, 0.0),
    9: (0.0, -0.0170804, -0.13996, 0.0852358, -0.0660252, -0.0044585, 0.0434865, 0.0100852, -0.0146625, 0.0, 0.0),
    10: (0.0, -0.031829, -0.0171876, 0.0500797, -0.0796515, -0.00628448, 0.0144384, 0.0150789, -0.00251534, -0.00302634, 0.00028196),
    11: (0.0, -0.0583969, 0.171229, -0.0093216, -0.0298684, -0.000376838, 0.00259425, 0.00134832, 0.000162483, -0.000262157, 1.018e-05),
    12: (-0.689277, -0.217538, 0.105269, 0.0077058, -0.00302378, -0.0018117, -4.38299e-05, 7.99037e-05, 1.1772e-05, 0.0, 0.0),
    13: (-72.6036, 0.221088, -0.434577, 0.294851, -0.0716751, -0.0104597, 0.004934, 0.000803016, -0.000278185, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.753, 0.391, 1.7292),  # 1
    (25.723, 0.02, None),
    (INF, 0.06, None),
    (-4.742, 0.36, 1.5346),
    (-9.827, 0.1, None),  # 5
    (-10.601, 0.355, 1.6349),
    (5.483, 0.4, None),
    (20.281, 0.4, 1.6349),
    (7.842, 0.22, None),
    (7.355, 0.533, 1.5346),  # 10
    (-2.035, 0.488, None),
    (-10.366, 0.41, 1.5346),
    (2.0, 0.21, None),
    (INF, 0.1, 1.5168),
    (INF, 0.477, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9285568B2/example-4")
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
