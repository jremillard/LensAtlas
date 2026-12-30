"""Miniature camera lens, 7 elements, 4.816 mm, f/1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24
    1: (0.0, 0.000526, 0.0051, -0.00575, 0.00454, -0.00179, 0.000331, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (4.349, -0.0207, 0.0107, -0.0247, 0.023, -0.0117, 0.00231, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-4.6, -0.0601, 0.016, -0.00713, 0.0156, -0.0118, 0.00292, 3.68e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-3.352, -0.0214, -0.0131, 0.0322, -0.0353, 0.0232, -0.00561, -2.41e-05, 0.0, 0.0, 0.0, 0.0),
    5: (5.377, -0.00535, -0.00334, -0.0182, 0.00304, 0.011, -0.00422, 8.16e-05, 0.0, 0.0, 0.0, 0.0),
    6: (100.0, -0.00905, 0.00796, -0.00968, -0.000419, 0.0212, -0.0204, 0.00674, 0.0, 0.0, 0.0, 0.0),
    7: (62.081, -0.0519, -0.0376, 0.0489, -0.0711, 0.0546, -0.0206, 0.0021, -0.000333, 0.00105, -0.000189, 0.0),
    8: (99.876, -0.0809, 0.00944, -0.0117, -0.00689, 0.00698, -0.000398, 1.24e-05, -0.000256, -0.000177, 0.000141, 0.0),
    9: (-98.505, -0.0614, 0.0344, -0.022, 0.00145, -0.000365, 0.00102, -6.81e-05, -0.000263, 7.33e-05, 0.0, 0.0),
    10: (-59.136, -0.0784, 0.0449, -0.0183, 0.00361, -0.000423, 5.25e-05, -1.93e-06, 2.79e-07, -2.48e-07, 0.0, 0.0),
    11: (-34.97, -0.0192, -0.00189, -0.00269, 0.000903, -8.86e-05, 2.07e-08, -5.53e-07, 5.95e-08, 3.27e-08, 5.32e-09, -1.21e-09),
    12: (-2.911, 0.0894, -0.0297, 0.00305, 5.99e-05, -1.84e-05, -2.99e-06, 9.49e-09, 3.06e-08, 5.15e-08, -1.38e-08, 1e-09),
    13: (-5.822, -0.0126, 0.00519, -0.000451, -9.09e-06, 1.43e-06, 1.58e-07, 2.58e-09, -7.55e-10, -1.1e-10, -3.99e-12, 9.03e-13),
    14: (0.438, -0.0636, 0.0195, -0.0056, 0.00101, -0.000104, 5.37e-06, -6.95e-08, -1.66e-09, -1.06e-10, -5.74e-12, 6.31e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.984, 0.746, 1.652),  # 1
    (3.355, 0.158, None),
    (2.844, 0.196, 1.661),
    (2.025, 0.063, None),
    (3.439, 0.515, 1.544),  # 5
    (24.342, 0.419, None),
    (-9.904, 0.311, 1.661),
    (-30.95, 0.209, None),
    (5.658, 0.368, 1.661),
    (5.021, 0.348, None),  # 10
    (5.224, 0.774, 1.544),
    (-2.099, 0.258, None),
    (-1.758, 0.379, 1.535),
    (4.186, 0.2, None),
    (INF, 0.21, 1.517),  # 15
    (INF, 0.598, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11294151B2/embodiment-2")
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
