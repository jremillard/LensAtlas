"""Miniature camera lens, 7 elements, 4.762 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.63565, -0.0049123, -0.0023825, -0.00065595, 0.00090566, -0.0007575, 0.00019041, -2.1771e-05),
    2: (-24.676, -0.030272, 0.036037, -0.019513, 0.0056404, -0.0013167, 0.00037638, -6.0083e-05),
    3: (2.4941, -0.072778, 0.061725, -0.031175, 0.011705, -0.0045054, 0.001362, -0.00010502),
    4: (3.9284, 0.006909, -0.030746, 0.07067, -0.098145, 0.074782, -0.031489, 0.0055136),
    5: (322.78, -0.068443, 0.068779, -0.16007, 0.1781, -0.11642, 0.03885, -0.004437),
    6: (-152.62, -0.059816, 0.10218, -0.19726, 0.18176, -0.09929, 0.031933, -0.004387),
    7: (-28.418, -0.059443, 0.094145, -0.11278, 0.067615, -0.018808, 0.0022181, -6.3654e-05),
    8: (27.314, -0.067948, 0.039206, -0.030387, 0.011284, 0.00061735, -0.0015661, 0.00029988),
    9: (-357.4, -0.020404, -0.013665, 0.039086, -0.042087, 0.018798, -0.0039169, 0.00031471),
    10: (-52.538, -0.10678, 0.055128, 0.015202, -0.032564, 0.014381, -0.0026899, 0.00018699),
    11: (-12.661, 0.023899, -0.10495, 0.090303, -0.04127, 0.0098097, -0.0011592, 5.5002e-05),
    12: (-406.46, 0.07987, -0.12749, 0.075812, -0.025284, 0.0047348, -0.00045798, 1.7774e-05),
    13: (-27.944, -0.1507, 0.047536, -0.0050457, -0.00018123, 8.6967e-05, -7.0413e-06, 1.8424e-07),
    14: (-6.3555, -0.085366, 0.034764, -0.0082943, 0.0011671, -9.6559e-05, 4.3986e-06, -8.6428e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.427, 0.693, 1.8983),  # 1
    (3.845, 0.03, None),
    (3.431, 0.199, 1.9002),
    (3.023, 0.683, None),
    (25.454, 0.338, 1.6667),  # 5
    (8.618, 0.051, None),
    (15.063, 0.845, 1.5462),
    (-10.703, 0.281, None),
    (5.066, 0.275, 1.6407),
    (2.728, 0.082, None),  # 10
    (2.351, 0.438, 1.5462),
    (6.597, 0.178, None),
    (2.47, 0.801, 1.5363),
    (1.715, 0.535, None),
    (INF, 0.21, 1.5183),  # 15
    (INF, 0.516, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11467375B2/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
