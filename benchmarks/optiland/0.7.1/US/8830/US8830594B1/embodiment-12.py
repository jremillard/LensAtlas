"""Miniature camera lens, 6 elements, 3.19 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.75282, -0.01729, -0.081298, 0.3997, -1.2375, 1.6808, -0.98323, 0.0),
    3: (-20.266, -0.11678, -0.0038638, -0.041518, -0.22334, 0.31945, -0.30678, 0.0),
    4: (-1.4295, -0.21131, -0.41998, 1.562, -3.7418, 4.1684, -2.1307, 0.0),
    5: (-5.0078, -0.07997, -0.22816, 0.43095, -0.54127, 0.3066, -0.10915, 0.0),
    6: (10.0, -0.067619, 0.14085, -0.52968, 0.74268, -0.55056, 0.17098, 0.0),
    7: (-3.0416, -0.13223, 0.050888, 0.051927, -0.18926, 0.10973, -0.001616, 0.0),
    8: (-1.5331, 0.14144, -0.19907, 0.43076, -0.45144, 0.2602, -0.069377, 0.0),
    9: (-1.148, -0.060456, 0.14, -0.11823, 0.11052, -0.050159, 0.0078723, 0.0),
    10: (-9.2657, 0.089876, -0.13674, 0.061483, -0.012113, -0.0018553, 0.0014956, -0.000215),
    11: (-1.0, 0.1845, -0.22824, 0.11742, -0.036076, 0.0065477, -0.00059362, 1.6693e-05),
    12: (-3.4524, -0.19078, 0.067653, -0.010832, 0.00085468, -3.8704e-05, 2.724e-06, -2.0499e-07),
    13: (-3.3537, -0.12898, 0.055422, -0.01472, 0.0024683, -0.00025749, 1.5433e-05, -4.1247e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.124, None),  # 1
    (2.028, 0.43, 1.535),
    (5.513, 0.159, None),
    (2.267, 0.229, 1.544),
    (2.269, 0.275, None),  # 5
    (-38.129, 0.55, 1.544),
    (-1.673, 0.172, None),
    (-0.692, 0.423, 1.65),
    (-1.439, 0.025, None),
    (2.292, 0.489, 1.544),  # 10
    (7.929, 0.025, None),
    (1.154, 0.574, 1.535),
    (1.051, 0.8, None),
    (INF, 0.175, 1.517),
    (INF, 0.409, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8830594B1/embodiment-12")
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
