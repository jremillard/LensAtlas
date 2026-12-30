"""Camera lens, 7 elements, 6.17 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.83, -0.01, 0.17, -0.78, 2.32, -4.74, 6.88, -7.21, 5.53, -3.09, 1.25, -0.36, 0.07, -0.01, 0.0),
    2: (15.36, -0.06, 0.43, -3.03, 13.58, -39.95, 80.55, -114.48, 116.48, -85.17, 44.37, -16.06, 3.84, -0.54, 0.03),
    3: (16.18, -0.08, 0.35, -2.16, 9.86, -30.68, 66.65, -103.41, 115.99, -94.19, 54.83, -22.29, 6.01, -0.97, 0.07),
    4: (3.88, -0.07, 0.62, -4.74, 23.57, -77.17, 173.86, -277.74, 319.76, -266.37, 159.17, -66.52, 18.47, -3.06, 0.23),
    5: (-95.0, 0.0, -0.12, 0.6, -1.95, 4.25, -6.35, 6.59, -4.72, 2.26, -0.66, 0.08, 0.01, -0.01, 0.0),
    6: (99.0, 0.02, -0.34, 1.83, -6.58, 16.36, -28.77, 36.4, -33.39, 22.2, -10.58, 3.51, -0.77, 0.1, -0.01),
    7: (99.0, 0.04, -0.49, 1.86, -4.69, 8.05, -9.64, 8.15, -4.86, 2.0, -0.54, 0.08, 0.0, 0.0, 0.0),
    8: (93.86, 0.0, -0.15, 0.41, -0.76, 0.95, -0.83, 0.52, -0.23, 0.07, -0.01, 0.0, 0.0, 0.0, 0.0),
    9: (13.88, -0.05, -0.01, 0.07, -0.1, 0.09, -0.06, 0.03, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-54.79, -0.07, 0.01, 0.02, -0.02, 0.01, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.27, 0.02, -0.03, 0.01, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-2.72, 0.05, -0.03, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-3.31, -0.08, 0.05, -0.02, 0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-18.4, -0.05, 0.02, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.29841, 0.76239, 1.547),  # 1
    (8.22112, 0.11438, None),
    (6.38617, 0.21051, 1.68),
    (3.81806, 0.46482, None),
    (25.87199, 0.43025, 1.642),  # 5
    (-96.68416, 0.30698, None),
    (-65.14354, 0.2755, 1.68),
    (19.20686, 0.34914, None),
    (9.76229, 0.37269, 1.571),
    (15.69514, 0.59161, None),  # 10
    (3.17056, 0.46896, 1.547),
    (10.95091, 1.26839, None),
    (-9.64588, 0.411, 1.547),
    (3.17913, 0.10832, None),
    (INF, 0.11, 1.519),  # 15
    (INF, 0.72206, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11808919B2/example-1")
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
