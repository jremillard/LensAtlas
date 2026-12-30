"""Miniature camera lens, 7 elements, 4.667 mm, f/1.845. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1061, -0.0082, 0.0469, -0.0925, 0.0811, -0.0129, -0.032, 0.0224, -0.0047, 0.0),
    2: (-36.188, -0.0502, 0.1624, -0.4029, 0.6931, -0.7643, 0.5021, -0.1789, 0.0264, 0.0),
    3: (0.0036, -0.0795, 0.2057, -0.548, 1.0742, -1.291, 0.9097, -0.3412, 0.052, 0.0),
    4: (0.4038, -0.0325, 0.0884, -0.3009, 0.7004, -0.9194, 0.6738, -0.2424, 0.0308, 0.0),
    5: (51.758, 0.0055, -0.1746, 0.5018, -0.9395, 1.1442, -0.9144, 0.4407, -0.0937, 0.0),
    6: (42.164, 0.0953, -0.4992, 1.0397, -1.2284, 0.8169, -0.2802, 0.0384, 4e-06, 0.0),
    7: (-4.7579, 0.1185, -0.4938, 0.8554, -0.8643, 0.5167, -0.185, 0.0417, -0.0054, 0.0),
    8: (-3.4393, 0.0492, -0.194, 0.3147, -0.3773, 0.3249, -0.1878, 0.063, -0.0088, 0.0),
    9: (-8.5449, -0.0638, 0.0289, -0.0884, 0.1649, -0.171, 0.0983, -0.0306, 0.0041, 0.0),
    10: (-18.064, -0.0543, -0.0172, 0.0321, -0.0179, 0.004, 5e-06, -0.0001, 8e-06, 0.0),
    11: (-4.6497, 0.0535, -0.0909, 0.0613, -0.0311, 0.011, -0.0026, 0.0004, -2e-05, 0.0),
    12: (-50.0, 0.0103, -0.0176, 0.0057, -0.0015, 0.0003, -4e-05, 2e-06, -6e-08, 0.0),
    13: (-2.606, -0.1177, 0.0192, -0.0004, -0.0001, -1e-05, 4e-06, -4e-07, 9e-09, 0.0),
    14: (-1.0102, -0.0979, 0.0187, -0.0024, 0.0001, 2e-05, -6e-06, 6e-07, -3e-08, 6e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.8987, 0.6486, 1.546),  # 1
    (7.3568, 0.025, None),
    (3.8789, 0.23, 1.667),
    (2.762, 0.3408, None),
    (-50.1242, 0.2819, 1.546),  # 5
    (-14.9889, 0.0597, None),
    (12.0498, 0.2698, 1.546),
    (12.5657, 0.2919, None),
    (9.5926, 0.35, 1.667),
    (5.2748, 0.3344, None),  # 10
    (6.8735, 0.8484, 1.546),
    (7.4933, 0.0591, None),
    (2.0337, 0.8836, 1.536),
    (1.8436, 0.3048, None),
    (INF, 0.21, 1.518),  # 15
    (INF, 0.6441, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11644647B2/table-57")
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
