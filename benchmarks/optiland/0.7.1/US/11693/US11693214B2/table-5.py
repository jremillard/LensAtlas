"""Miniature camera lens, 6 elements, 3.95 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.4418, 0.059884, 0.01252, -0.071245, 0.14101, -0.1503, 0.082919, -0.019445),
    2: (-58.2503, -0.17031, 0.353, -0.49955, 0.53066, -0.40669, 0.1844, -0.03678),
    3: (-22.2498, -0.082834, 0.17005, -0.1363, 0.053446, -0.0098162, 0.0, 0.0),
    4: (-8.8489, 0.043748, 0.04825, -0.016099, 0.010532, 0.0, 0.0, 0.0),
    5: (11.2779, -0.0803, 0.026901, -0.080864, 0.15107, -0.11364, 0.02353, 0.020176),
    6: (18.0, -0.065578, 0.039312, -0.23502, 0.31615, -0.18188, 0.020441, 0.017567),
    7: (9.1913, -0.0091358, 0.255, -0.55098, 0.4814, -0.20903, 0.032763, 0.0017135),
    8: (-8.4608, 0.023723, 0.13952, -0.44187, 0.4678, -0.23769, 0.059287, -0.0058798),
    9: (8.586, 0.24015, -0.37778, 0.16217, -0.018838, -0.0041738, 0.0013279, -0.00010689),
    10: (-69.0021, 0.22254, -0.36616, 0.21163, -0.067669, 0.01333, -0.0015119, 7.4009e-05),
    11: (-64.2647, -0.2546, 0.031826, 0.064993, -0.034925, 0.0077475, -0.00081718, 3.3285e-05),
    12: (-6.9206, -0.19219, 0.10351, -0.030228, 0.0041863, -0.00012383, -3.0892e-05, 2.5932e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6598, 0.7038, 1.55),  # 1
    (6.7785, 0.0869, None),
    (2.9932, 0.39, 1.92),
    (1.9755, 0.3512, None),
    (7.6402, 0.476, 1.54),  # 5
    (-70.4453, 0.3561, None),
    (-6.5059, 0.4473, 1.54),
    (-2.0647, 0.03, None),
    (-39.9288, 0.3904, 1.65),
    (-11.3881, 0.1414, None),  # 10
    (2.8972, 0.349, 1.54),
    (1.0339, 0.5708, None),
    (INF, 0.11, 1.52),
    (INF, 0.3371, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11693214B2/table-5")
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
