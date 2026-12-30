"""Miniature camera lens, 7 elements, 2.09 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-45.0452, 0.0013864, -7.4957e-05, -1.5006e-05, 1.5003e-06, -3.565e-08),
    2: (-0.7373, 3.8141e-05, 0.0075954, -0.00034409, 0.00059189, 2.1724e-05),
    3: (0.0834, -0.0090162, -0.0070529, -0.0011214, -0.013471, 0.0),
    4: (1.0176, 0.0079493, -0.0032887, -0.016119, -0.013241, 0.0),
    5: (10.1271, -0.0074821, -0.013155, -0.01998, 0.0055687, 0.0),
    6: (-73.4578, 0.0069096, -0.010848, 0.0026126, -0.0076284, 0.0),
    8: (0.9335, -0.005984, 0.0062424, 0.0, 0.0, 0.0),
    9: (0.9389, -0.017361, 0.011947, 0.015103, -0.0034832, 0.0),
    10: (-99.0, -0.11023, 0.032461, -0.016562, -0.012644, 0.0),
    11: (-22.4596, -0.067863, 0.056271, -0.02658, 0.0044967, 0.0),
    12: (-75.0202, -0.016919, 0.0033976, 0.0017396, -0.00068528, 0.0),
    13: (-3.5764, -0.0079257, -0.012379, 0.00018225, 0.00031185, 0.0),
    14: (0.2456, 0.0070751, -0.030994, 0.010029, -0.00074032, 0.0),
    15: (0.0, -0.054507, 0.0062363, -0.00015055, -1.9691e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.5718, 0.22, 1.54),  # 1
    (1.317, 1.8738, None),
    (1.629, 0.3036, 1.55),
    (2.5075, 0.3225, None),
    (-5.455, 0.2395, 1.67),  # 5
    (-11.3444, 0.1572, None),
    (INF, -0.1372, None),
    (2.4741, 0.5225, 1.55),
    (-2.712, 0.5981, None),
    (8.7456, 0.2789, 1.67),  # 10
    (3.5669, 0.2397, None),
    (5.7376, 1.4125, 1.54),
    (-1.7439, 0.4062, None),
    (-2.128, 0.22, 1.67),
    (6.7708, 0.8426, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11067777B2/table-2")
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
