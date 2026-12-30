"""Miniature camera lens, 5 elements, 5.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1415, -0.0046199, -0.053784, 0.1751, -0.37891, 0.42891, -0.21863, -0.031405, 0.081724, -0.02602),
    2: (-16.3201, -0.018771, 0.44585, -1.3816, 2.1547, -1.3159, -1.1037, 2.5603, -1.7385, 0.42669),
    3: (15.869, -0.16372, 0.59507, -0.349, -5.0936, 21.997, -44.976, 51.576, -31.801, 8.2202),
    4: (0.4882, -0.13278, 1.0201, -6.0882, 42.665, -200.4, 591.34, -1047.5, 1019.7, -417.3),
    6: (-6.0622, 0.28628, -0.92109, 10.812, -74.428, 317.25, -852.84, 1406.4, -1298.1, 513.71),
    7: (-4.333, 0.2784, 0.70752, -8.6897, 59.441, -253.13, 669.52, -1070.7, 947.07, -355.37),
    8: (13.9308, -0.052166, 0.31512, -0.83171, 1.1516, -0.94364, 0.46968, -0.13795, 0.021839, -0.0014283),
    9: (-14.6331, -0.18311, 0.28139, -0.28474, 0.15601, -0.049529, 0.0069734, 0.0017513, -0.00092148, 0.00010855),
    10: (-7.8551, -0.18365, -0.53032, 1.7227, -2.1208, 1.4329, -0.57531, 0.13737, -0.018088, 0.0010142),
    11: (-99.0, -0.065143, -0.40786, 0.83379, -0.76952, 0.41449, -0.13847, 0.028328, -0.0032561, 0.0001612),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3574, 0.913, 1.55),  # 1
    (-9.3705, 0.06, None),
    (4.612, 0.24, 1.67),
    (1.5623, 0.2516, None),
    (INF, 0.058, None),  # 5
    (-18.3231, 0.24, 1.55),
    (5.182, 1.2853, None),
    (-6.4826, 0.568, 1.65),
    (-4.5554, 0.1241, None),
    (-3.8718, 0.33, 1.54),  # 10
    (-27.6606, 0.2771, None),
    (INF, 0.21, 1.52),
    (INF, 0.3929, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11029495B2/table-10")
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
