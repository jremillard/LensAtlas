"""Miniature camera lens, 6 elements, 4.2537 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-1.233, 0.049, -0.121, 0.464, -0.988, 1.249, -0.931, 0.375, -0.063),
    2: (-22.535, -0.095, 0.13, -0.044, -0.267, 0.545, -0.5, 0.235, -0.046),
    3: (23.337, -0.179, 0.311, -0.184, -0.459, 1.268, -1.389, 0.764, -0.173),
    4: (4.13, -0.072, -0.089, 1.39, -4.502, 7.772, -7.675, 4.121, -0.933),
    5: (-0.663, -0.103, -0.161, 1.51, -5.53, 10.594, -11.386, 6.469, -1.5),
    6: (-0.956, -0.095, -0.159, 1.069, -3.009, 4.498, -3.818, 1.726, -0.319),
    7: (-23.842, -0.211, 0.207, -0.167, -0.044, 0.254, -0.268, 0.122, -0.02),
    8: (-18.958, -0.256, 0.363, -0.619, 0.741, -0.568, 0.262, -0.065, 0.007),
    9: (-58.401, 0.031, -0.061, 0.065, -0.056, 0.024, -0.005, 0.001, 0.0),
    10: (-1.01, 0.109, -0.084, 0.089, -0.07, 0.029, -0.007, 0.001, 0.0),
    11: (-6.784, -0.111, 0.027, 0.009, -0.005, 0.001, 0.0, 0.0, 0.0),
    12: (-3.126, -0.12, 0.053, -0.018, 0.005, -0.001, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.667, 0.662, 1.546),  # 1
    (5.513, 0.086, None),
    (6.379, 0.219, 1.667),
    (3.19, 0.285, None),
    (4.42, 0.291, 1.546),  # 5
    (5.02, 0.35, None),
    (3.37, 0.25, 1.62),
    (3.135, 0.44, None),
    (5.646, 0.555, 1.546),
    (-2.337, 0.51, None),  # 10
    (-2.161, 0.34, 1.536),
    (3.6, 0.1, None),
    (INF, 0.11, 1.518),
    (INF, 0.701, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11269161B2/table-3")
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
