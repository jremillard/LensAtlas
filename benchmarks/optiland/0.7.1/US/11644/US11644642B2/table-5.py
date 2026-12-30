"""Miniature camera lens, 7 elements, 6 mm, f/2.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.841, 0.019, -0.008, 0.039, -0.072, 0.077, -0.047, 0.015, -0.002),
    2: (26.507, -0.011, 0.055, -0.131, 0.195, -0.185, 0.107, -0.034, 0.004),
    3: (15.248, 0.017, 0.078, -0.18, 0.288, -0.292, 0.184, -0.063, 0.009),
    4: (6.857, 0.019, 0.022, 0.064, -0.227, 0.378, -0.332, 0.156, -0.03),
    5: (0.0, -0.123, 0.087, -0.056, 0.17, -0.293, 0.266, -0.124, 0.023),
    6: (0.0, -0.131, 0.141, -0.174, 0.362, -0.467, 0.353, -0.146, 0.025),
    7: (-95.502, -0.064, 0.013, 0.014, 0.006, -0.024, 0.021, -0.008, 0.001),
    8: (-1.463, -0.054, 0.001, 0.02, -0.037, 0.042, -0.026, 0.009, -0.001),
    9: (83.726, -0.054, 0.043, -0.072, 0.05, -0.018, 0.002, 0.0, 0.0),
    10: (19.055, -0.081, 0.164, -0.218, 0.154, -0.064, 0.016, -0.002, 0.0),
    11: (6.205, -0.039, 0.115, -0.168, 0.112, -0.043, 0.011, -0.002, 0.0),
    12: (3.301, 0.035, -0.009, -0.027, 0.022, -0.008, 0.001, 0.0, 0.0),
    13: (35.076, -0.109, 0.031, -0.005, 0.001, 0.0, 0.0, 0.0, 0.0),
    14: (-0.12, -0.149, 0.064, -0.026, 0.008, -0.002, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.83, 0.806, 1.546),  # 1
    (9.862, 0.115, None),
    (127.068, 0.206, 1.689),
    (6.001, 0.355, None),
    (10.749, 0.181, 1.68),  # 5
    (7.606, 0.322, None),
    (INF, 0.516, 1.669),
    (-11.676, 0.701, None),
    (77.052, 0.361, 1.546),
    (-11.858, 0.208, None),  # 10
    (-6.355, 0.248, 1.621),
    (-5.946, 0.594, None),
    (-35.464, 0.354, 1.546),
    (2.901, 0.506, None),
    (INF, 0.11, 1.518),  # 15
    (INF, 0.638, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11644642B2/table-5")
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
