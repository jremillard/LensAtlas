"""Camera lens, 6 elements, 16.57 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-8.63, 0.00251, -0.000407, 0.000107, -1.89e-05, 2.22e-06, -1.72e-07, 8.56e-09, -2.46e-10, 3.13e-12),
    3: (5.01, 0.00119, -0.000535, 0.000184, -4e-05, 5.84e-06, -5.65e-07, 3.48e-08, -1.23e-09, 1.88e-11),
    7: (0.795, -0.000882, 0.00041, -0.000622, 0.000357, -0.000121, 2.49e-05, -3.09e-06, 2.12e-07, -6.26e-09),
    8: (-0.0337, 0.00601, -0.00125, 0.000216, -4.93e-05, 1.4e-05, -3.17e-06, 4.54e-07, -3.65e-08, 1.21e-09),
    9: (3.42, -0.000343, 0.000195, 2.3e-05, -2.32e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.931, -0.00376, 0.000308, 0.00086, -0.000174, -0.000117, 8.35e-05, -2.22e-05, 2.78e-06, -1.37e-07),
    11: (-99.0, -0.00297, -6.88e-06, 0.000193, -5.1e-05, -3.83e-06, 5.49e-07, 1.01e-08, 8.85e-10, 2.62e-13),
    12: (79.0, 0.00406, -6.93e-05, -0.000155, -1.42e-05, 1.17e-06, 2.06e-07, -1.88e-08, -8.3e-11, -4.18e-12),
    13: (-62.1, 0.00651, 0.000963, -0.00153, 0.000429, -5.74e-05, 4.35e-06, -1.91e-07, 4.62e-09, -4.74e-11),
    14: (-1.89, 0.00811, 0.000817, -0.00256, 0.00111, -0.000261, 3.74e-05, -3.21e-06, 1.49e-07, -2.86e-09),
    15: (-1.53e-05, -0.00271, -0.00644, 0.00981, -0.0147, 0.0137, -0.00823, 0.00337, -0.000962, 0.000192),
    16: (-1.74, -0.0134, -0.00159, 0.00169, -0.00103, 0.000336, 3.68e-05, -8.96e-05, 4.38e-05, -1.23e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (9.041, 1.3, 1.536),
    (13.746, 1.15, None),
    (INF, 3.2, 1.931),
    (INF, 3.2, 1.931),  # 5
    (INF, 3.3, None),
    (4.109, 1.981, 1.536),
    (-11.432, 0.1, None),
    (-11.616, 0.896, 1.619),
    (4.165, 1.681, None),  # 10
    (-41.234, 0.4, 1.546),
    (-26.956, 0.108, None),
    (-17.051, 1.065, 1.667),
    (-4.103, 0.753, None),
    (-44.177, 0.66, 1.644),  # 15
    (6.624, 4.234, None),
    (INF, 0.21, 1.518),
    (INF, 1.011, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12823948B2/embodiment-13")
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
