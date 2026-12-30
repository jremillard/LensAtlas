"""Miniature camera lens, 7 elements, 4.87 mm, f/1.4848. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9867, -0.0114, 0.0111, -0.0538, 0.0917, -0.0925, 0.0542, -0.0183, 0.0033, -0.0003),
    2: (-12.035, 0.0479, -0.173, 0.2637, -0.3194, 0.2597, -0.1301, 0.0386, -0.0062, 0.0004),
    3: (-0.9455, -0.0107, -0.0528, 0.1054, -0.1922, 0.2187, -0.1388, 0.0499, -0.0096, 0.0008),
    4: (3.0384, -0.0418, 0.2162, -0.5714, 0.8143, -0.6941, 0.3642, -0.1154, 0.0202, -0.0015),
    5: (10.164, -0.0842, 0.2583, -0.5961, 0.8439, -0.7413, 0.4043, -0.1328, 0.0241, -0.0018),
    6: (2.0809, -0.0648, 0.1424, -0.2905, 0.4095, -0.3776, 0.2224, -0.0802, 0.0163, -0.0014),
    7: (-13.097, -0.0215, -0.0518, 0.145, -0.2583, 0.2777, -0.1843, 0.0733, -0.0157, 0.0014),
    8: (5.8592, -0.0435, 0.0377, -0.0856, 0.1074, -0.0887, 0.0479, -0.0161, 0.0031, -0.0003),
    9: (-43.521, -0.0279, 0.0228, 0.0104, -0.0468, 0.0468, -0.0253, 0.0078, -0.0013, 9e-05),
    10: (-17.628, -0.0671, 0.0426, -0.0048, -0.0103, 0.0068, -0.0022, 0.0004, -4e-05, 1e-06),
    11: (-9.8081, 0.0426, -0.1025, 0.0919, -0.0514, 0.0177, -0.0039, 0.0006, -5e-05, 2e-06),
    12: (-0.0695, 0.0048, -0.0496, 0.0379, -0.0164, 0.004, -0.0005, 4e-05, -8e-07, -1e-08),
    13: (-0.6908, -0.2261, 0.0409, 0.0129, -0.0077, 0.0017, -0.0002, 1e-05, -6e-07, 1e-08),
    14: (-1.419, -0.2123, 0.0904, -0.0281, 0.0063, -0.001, 9e-05, -6e-06, 2e-07, -2e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.2813, 0.4941, 1.546),  # 1
    (2.719, 0.1308, None),
    (2.709, 0.6, 1.546),
    (37.2451, 0.025, None),
    (11.096, 0.23, 1.679),  # 5
    (4.326, 0.482, None),
    (8.7091, 0.3517, 1.656),
    (14.9889, 0.4926, None),
    (5.3406, 0.4257, 1.679),
    (2.9721, 0.1952, None),  # 10
    (2.1211, 0.5425, 1.546),
    (4.9818, 0.4212, None),
    (2.4999, 0.5046, 1.546),
    (1.4794, 0.223, None),
    (INF, 0.21, 1.518),  # 15
    (INF, 0.6566, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11789239B2/table-55")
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
