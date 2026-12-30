"""Wide-angle lens, 5 elements, 1.92 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.11729, -0.080194, 0.047404, -0.020558, 0.0056172, -0.00084995, 5.3751e-05),
    2: (0.0, 0.19808, -0.13565, 0.19392, -0.18434, 0.11239, -0.035806, 0.0045041),
    4: (0.0, 0.0006249, -0.027454, 0.037529, -0.029048, 0.0081222, 0.00024475, -0.00031358),
    5: (0.0, -0.0051646, -0.00016051, -0.000386, 3.2977e-05, -0.00064042, 0.00028798, -4.341e-05),
    6: (0.0, -0.008335, 0.0062359, -0.0013541, -3.5451e-05, -7.0651e-06, 9.1261e-06, -7.9786e-07),
    7: (0.0, -0.0065152, -0.017799, 0.014323, -0.005159, 0.000928, -8.4005e-05, 3.1848e-06),
    8: (0.0, 0.046019, -0.039364, 0.017688, -0.0055451, 0.0010104, -8.54e-05, 1.8279e-06),
    9: (0.0, 0.094316, -0.10497, 0.063523, -0.023962, 0.0054211, -0.00066174, 3.3489e-05),
    10: (0.0, 0.082042, -0.12853, 0.066088, -0.031679, 0.010151, -0.0016932, 0.0001104),
    11: (0.0, 0.12313, -0.099572, 0.023486, -0.0020742, -5.9214e-05, 1.7573e-05, -4.6775e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.9384, 0.5321, 1.53),  # 1
    (2.5737, 0.7389, None),
    (INF, 0.2171, None),
    (-395.3285, 1.4573, 1.62),
    (-2.4371, 0.0501, None),  # 5
    (4.1931, 0.9518, 1.53),
    (6.6289, 0.7731, None),
    (7.3608, 0.8933, 1.62),
    (-5.3825, 0.249, None),
    (2.2238, 0.7093, 1.53),  # 10
    (2.9899, 0.4751, None),
    (INF, 0.21, 1.52),
    (INF, 0.5231, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11226471B2/embodiment-7")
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
