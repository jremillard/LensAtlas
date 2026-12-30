"""Telephoto lens, 8 elements, 21 mm, f/2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.75, 0.00125, 4.31e-06, -1.2e-06, 5.12e-07, -9.41e-08, 1.04e-08, -6.68e-10, 2.32e-11, -3.36e-13),
    3: (10.7, 0.000356, 6.5e-06, 4.46e-07, -1.93e-07, 2.68e-08, -1.98e-09, 7.34e-11, -1.31e-12, 9.01e-15),
    7: (0.878, -0.00151, -0.000261, 0.000101, -5.48e-05, 1.86e-05, -4.16e-06, 5.67e-07, -4.32e-08, 1.39e-09),
    8: (-4.58, 0.00521, -0.00211, 0.000808, -0.000229, 4.47e-05, -5.77e-06, 4.34e-07, -1.44e-08, 3.81e-11),
    9: (0.412, -0.000147, 5.49e-05, 1.07e-05, 2.02e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.12, -0.0062, 0.00251, -0.00107, 0.000423, -0.000124, 2.92e-05, -4.73e-06, 4.57e-07, -2.01e-08),
    11: (52.1, 0.000403, 4.71e-05, 1.57e-05, 1.24e-05, -6.64e-07, 0.0, 0.0, 0.0, 0.0),
    12: (76.1, 0.00082, 0.000418, 1.91e-05, -2.63e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-11.3, 0.000429, 0.00121, -0.000123, -2.23e-05, 5.11e-06, -4.09e-07, 1.64e-08, -3.34e-10, 2.74e-12),
    14: (-0.51, 0.00279, -0.000212, -0.000202, 2.81e-05, -3.48e-06, 1.01e-06, -1.35e-07, 7.47e-09, -1.48e-10),
    15: (0.0, -0.00335, -0.00115, -0.000198, 2.95e-05, -1.09e-06, 0.0, 0.0, 0.0, 0.0),
    16: (8.68, -0.008, -0.000317, -2.18e-05, 1.01e-05, -1.06e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (9.365, 1.286, 1.535),
    (15.772, 1.414, None),
    (INF, 3.0, 1.717),
    (INF, 3.0, 1.717),  # 5
    (INF, 2.631, None),
    (4.477, 1.793, 1.535),
    (-18.402, 0.28, None),
    (-13.3, 0.292, 1.614),
    (3.892, 0.511, None),  # 10
    (23.464, 1.743, 1.544),
    (22.018, 0.361, None),
    (22.487, 1.468, 1.66),
    (-6.776, 0.146, None),
    (-95.19, 1.452, 1.639),  # 15
    (8.957, 5.392, None),
    (INF, 0.21, 1.518),
    (INF, 3.225, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12823948B2/table-3")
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
