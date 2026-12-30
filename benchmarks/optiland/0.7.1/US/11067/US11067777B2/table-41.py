"""Miniature camera lens, 7 elements, 1.3 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (8.3872, -0.0074484, 0.00018146, 2.1218e-05, -1.6507e-06, -3.565e-08),
    2: (-0.5053, 0.015942, -0.0020335, 0.0048605, -0.0018923, 2.1724e-05),
    3: (-1.4486, -0.0084429, -0.014517, 0.0018873, -0.0064166, 2.296e-28),
    4: (85.6668, -0.024558, -0.03315, -0.014564, 2.1676e-05, 0.0),
    5: (74.6697, -0.013827, -0.047338, -0.034528, 0.00028322, 0.0),
    6: (99.0, 0.011061, -0.02232, -0.028305, -0.00086762, 0.0),
    8: (-0.1739, -0.0061893, 0.0044227, -0.0029603, 0.0027664, 0.0),
    9: (3.6202, -0.059389, 0.035069, 0.022365, -0.0076794, 0.0),
    10: (6.1375, -0.050357, 0.023768, 0.030652, -0.013995, 0.0),
    11: (88.7482, 0.051637, 0.020798, 0.011826, -0.0031278, 0.0),
    12: (2.3462, -0.052543, -0.0096078, 0.0020843, -0.0054075, 0.0),
    13: (2.6429, -0.04219, 0.0061484, 0.0031427, -0.0018954, 0.0),
    14: (0.2911, -0.020163, -0.0021441, 0.003368, 0.0088409, 0.0),
    15: (99.0, -0.0091787, 0.0014391, 0.0025869, -0.00017348, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.485, 0.23, 1.54),  # 1
    (1.1911, 2.8528, None),
    (3.8454, 0.4484, 1.55),
    (-12.806, 0.0914, None),
    (-9.2138, 0.23, 1.67),  # 5
    (-26.111, 0.03, None),
    (INF, 0.03, None),
    (1.8814, 0.7518, 1.55),
    (-3.4353, 0.4928, None),
    (-3.5099, 0.23, 1.67),  # 10
    (16.254, 0.03, None),
    (2.4791, 0.8314, 1.54),
    (-2.4871, 0.4065, None),
    (-1.4819, 0.23, 1.67),
    (-15.1467, 0.315, None),  # 15
    (INF, 0.0, None),
    (INF, 0.3, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11067777B2/table-41")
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
