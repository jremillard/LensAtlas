"""Miniature camera lens, 6 elements, 3.98 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.7162, 0.068227, -0.011518, -0.011816, 0.024427, -0.026633, 0.012275, -0.0027202),
    2: (-69.9, -0.12625, 0.18691, -0.19308, 0.074506, 0.0058693, -0.0096416, 0.00058356),
    3: (-15.6913, -0.11812, 0.26001, -0.23607, 0.20256, -0.26072, 0.24229, -0.081989),
    4: (-15.5077, 0.065486, -0.053632, 0.39159, -0.85693, 1.1526, -0.91779, 0.35398),
    5: (-23.8969, -0.11739, -0.12218, 0.67447, -1.9742, 3.2062, -2.7486, 0.97461),
    6: (-61.0322, -0.076699, -0.0094702, -0.1284, 0.20427, -0.15716, 0.056057, -0.0021937),
    7: (-23.8512, 0.018498, 0.17299, -0.4735, 0.47714, -0.26756, 0.074336, -0.006822),
    8: (-9.8142, 0.0057537, 0.073887, -0.2409, 0.26763, -0.14389, 0.03775, -0.0039006),
    9: (-1.7, 0.18721, -0.39636, 0.25939, -0.10308, 0.029887, -0.0054309, 0.00042185),
    10: (-69.9, 0.18361, -0.38288, 0.2747, -0.11433, 0.029185, -0.0041006, 0.00023717),
    11: (-69.9, -0.24432, 0.02803, 0.073817, -0.043451, 0.010863, -0.0013117, 6.221e-05),
    12: (-6.9081, -0.19598, 0.11947, -0.043589, 0.0095162, -0.0012232, 7.9791e-05, -1.5884e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6242, 0.9309, 1.5),  # 1
    (9.2159, 0.1043, None),
    (2.9901, 0.24, 1.67),
    (2.163, 0.3326, None),
    (9.0274, 0.4616, 1.55),  # 5
    (9.5472, 0.2949, None),
    (-7.5808, 0.472, 1.54),
    (-1.9191, 0.03, None),
    (INF, 0.3831, 1.65),
    (-46.6777, 0.1345, None),  # 10
    (3.5248, 0.3538, 1.54),
    (1.1317, 0.5652, None),
    (INF, 0.11, 1.52),
    (INF, 0.3371, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996440B2/table-20")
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
