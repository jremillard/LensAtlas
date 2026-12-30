"""Miniature camera lens, 7 elements, 4.46 mm, f/1.75. Optiland 0.7.1.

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
    1: (-2.0764, 0.0167, -0.0104, 0.00995, -0.0231, 0.0299, -0.0272, 0.0161, -0.00492, 0.000564),
    2: (-10.0747, 0.0325, -0.151, 0.225, -0.343, 0.466, -0.407, 0.211, -0.0582, 0.00639),
    3: (-8.1278, 0.0616, -0.129, 0.118, -0.0752, 0.016, 0.117, -0.173, 0.0962, -0.0197),
    4: (-24.035, -0.0602, -0.0496, 0.297, -0.766, 1.33, -1.5, 1.03, -0.386, 0.0593),
    5: (0.0, -0.0806, -0.00599, 0.363, -1.0, 1.67, -1.85, 1.29, -0.5, 0.0811),
    6: (-1.8182, -0.0222, 0.0121, 0.161, -0.447, 0.616, -0.485, 0.203, -0.0197, -0.00989),
    7: (0.0, -0.0683, 0.0455, -0.375, 1.14, -2.2, 2.7, -2.05, 0.888, -0.17),
    8: (50.0, -0.0435, -0.0515, 0.196, -0.674, 1.2, -1.25, 0.778, -0.261, 0.0357),
    9: (0.0, -0.0436, 0.0158, 0.0987, -0.305, 0.373, -0.287, 0.149, -0.045, 0.00569),
    10: (50.0, -0.0948, -0.0355, 0.22, -0.318, 0.245, -0.118, 0.0375, -0.00726, 0.000637),
    11: (-1.898, 0.0205, -0.206, 0.295, -0.286, 0.185, -0.0783, 0.0207, -0.00304, 0.000187),
    12: (0.0, 0.105, -0.119, 0.0663, -0.0288, 0.00979, -0.00241, 0.000393, -3.66e-05, 1.45e-06),
    13: (-3.2293, -0.432, 0.374, -0.238, 0.104, -0.0299, 0.0055, -0.000627, 4.03e-05, -1.12e-06),
    14: (-4.2473, -0.205, 0.149, -0.0785, 0.0281, -0.00668, 0.00104, -0.000103, 5.84e-06, -1.45e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.9062, 0.4472, 1.54),  # 1
    (2.1872, 0.1032, None),
    (2.0269, 0.5384, 1.55),
    (13.2605, 0.03, None),
    (9.4932, 0.21, 1.67),  # 5
    (3.7084, 0.441, None),
    (76.4369, 0.3617, 1.55),
    (-18.9852, 0.2897, None),
    (-7.8748, 0.3, 1.67),
    (-28.2589, 0.2137, None),  # 10
    (3.1957, 0.6285, 1.55),
    (36.0535, 0.3112, None),
    (1.5668, 0.3167, 1.54),
    (0.9219, 0.8031, None),
    (INF, 0.2495, 1.52),  # 15
    (INF, 0.106, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996441B2/table-28")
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
