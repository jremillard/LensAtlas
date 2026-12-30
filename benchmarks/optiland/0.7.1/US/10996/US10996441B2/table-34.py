"""Miniature camera lens, 7 elements, 4.37 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.2605, 0.015, -0.0119, 0.0209, -0.0532, 0.0727, -0.0623, 0.0328, -0.00934, 0.00106),
    2: (-10.326, 0.0371, -0.17, 0.268, -0.419, 0.564, -0.49, 0.254, -0.0706, 0.00796),
    3: (-8.0217, 0.0623, -0.131, 0.112, -0.0419, -0.0418, 0.161, -0.185, 0.0937, -0.0181),
    4: (-15.7748, -0.0607, -0.0443, 0.28, -0.716, 1.22, -1.36, 0.927, -0.345, 0.053),
    5: (0.0, -0.0799, -0.00747, 0.366, -1.01, 1.7, -1.89, 1.33, -0.521, 0.0856),
    6: (-1.9193, -0.0218, 0.00996, 0.168, -0.465, 0.688, -0.655, 0.405, -0.14, 0.0187),
    7: (0.0, -0.0642, 0.000566, -0.112, 0.333, -0.687, 0.917, -0.747, 0.35, -0.0722),
    8: (50.0, -0.0357, -0.137, 0.526, -1.4, 2.18, -2.08, 1.21, -0.384, 0.051),
    9: (0.0, -0.0288, -0.0671, 0.259, -0.449, 0.395, -0.204, 0.0669, -0.0131, 0.00107),
    10: (50.0, -0.0655, -0.16, 0.452, -0.578, 0.426, -0.194, 0.0547, -0.00881, 0.000618),
    11: (-1.3962, 0.0363, -0.248, 0.354, -0.331, 0.202, -0.0802, 0.0199, -0.00276, 0.000162),
    12: (0.0, 0.0911, -0.0976, 0.0526, -0.0241, 0.00874, -0.00222, 0.000363, -3.33e-05, 1.29e-06),
    13: (-3.4492, -0.466, 0.419, -0.275, 0.123, -0.036, 0.00674, -0.000777, 5.05e-05, -1.41e-06),
    14: (-4.2473, -0.225, 0.172, -0.0964, 0.036, -0.00878, 0.00138, -0.000137, 7.75e-06, -1.91e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.9596, 0.4385, 1.54),  # 1
    (2.1192, 0.089, None),
    (1.9673, 0.5822, 1.55),
    (12.6041, 0.03, None),
    (8.5578, 0.21, 1.67),  # 5
    (3.6384, 0.408, None),
    (25.254, 0.3556, 1.55),
    (-30.6512, 0.2968, None),
    (-10.4197, 0.3069, 1.67),
    (-436.021, 0.2095, None),  # 10
    (2.937, 0.6735, 1.55),
    (17.4679, 0.284, None),
    (1.4338, 0.3103, 1.54),
    (0.8895, 0.7951, None),
    (INF, 0.2495, 1.52),  # 15
    (INF, 0.106, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996441B2/table-34")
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
