"""Miniature camera lens, 5 elements, 3.81 mm, f/1.82. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0019225, 0.0961, -0.65147, 2.9133, -8.1496, 14.283, -15.251, 9.0501, -2.3073),
    2: (0.0, -0.10111, 0.028899, 0.5736, -2.972, 8.511, -14.841, 14.539, -6.6946, 0.79843),
    3: (0.0, -0.10687, 0.35211, -0.77509, 4.3468, -18.981, 48.636, -72.094, 57.879, -19.456),
    4: (0.0, -0.010104, 0.24482, 0.19775, -1.6052, 3.0935, -0.73927, -5.2952, 6.8315, -1.7226),
    5: (0.0, -0.239, -0.20075, 2.2185, -18.528, 86.986, -248.21, 420.81, -391.26, 154.07),
    6: (0.0, -0.17926, -0.04287, -0.24032, 1.6511, -5.5808, 10.609, -11.513, 6.6088, -1.5145),
    7: (0.0, 0.014255, -0.077922, 0.0073126, 0.1062, -0.18695, 0.15727, -0.073109, 0.018058, -0.0018381),
    8: (-2.1004, 0.10623, -0.12868, 0.1123, -0.039647, -0.0030414, 0.0065632, -0.0019826, 0.00024718, -1.0545e-05),
    9: (0.0, -0.1107, -0.013466, 0.1171, -0.083871, 0.031013, -0.0069438, 0.00095519, -7.4806e-05, 2.5696e-06),
    10: (-1.0, -0.24665, 0.16521, -0.088878, 0.035916, -0.010477, 0.0020875, -0.00026761, 1.9929e-05, -6.5536e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3423, 0.6136, 1.55),  # 1
    (6.0014, 0.0774, None),
    (-22.0, 0.23, 1.67),
    (6.2206, 0.3025, None),
    (-8.6918, 0.3905, 1.55),  # 5
    (-5.9576, 0.5587, None),
    (-25.1797, 0.4651, 1.55),
    (-1.7761, 0.5078, None),
    (-2.4363, 0.306, 1.54),
    (2.3746, 0.312, None),  # 10
    (INF, 0.21, 1.52),
    (INF, 0.3864, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11561377B2/table-3")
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
