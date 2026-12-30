"""Miniature camera lens, 6 elements, 4.697 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-1.359, 0.025, 0.011, -0.018, 0.026, -0.029, 0.02, -0.008, 0.001),
    2: (-45.775, -0.083, 0.135, -0.196, 0.256, -0.252, 0.157, -0.055, 0.008),
    3: (22.884, -0.163, 0.249, -0.241, 0.227, -0.222, 0.172, -0.077, 0.014),
    4: (5.025, -0.104, 0.223, -0.316, 0.478, -0.576, 0.451, -0.193, 0.036),
    5: (-99.0, -0.091, -0.029, 0.27, -0.904, 1.504, -1.384, 0.664, -0.127),
    6: (-9.479, -0.112, 0.03, 0.099, -0.404, 0.616, -0.491, 0.202, -0.033),
    7: (-27.514, -0.093, 0.091, -0.097, 0.08, -0.045, 0.015, -0.003, 0.0),
    8: (-21.909, -0.076, 0.019, -0.007, 0.006, -0.005, 0.002, 0.0, 0.0),
    9: (-25.621, 0.019, -0.018, 0.004, 0.001, -0.002, 0.001, 0.0, 0.0),
    10: (-1.483, 0.074, -0.031, 0.02, -0.012, 0.004, -0.001, 0.0, 0.0),
    11: (-7.623, -0.065, 0.001, 0.011, -0.004, 0.001, 0.0, 0.0, 0.0),
    12: (-1.44, -0.071, 0.019, -0.004, 0.001, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.8, 0.737, 1.546),  # 1
    (6.12, 0.1, None),
    (6.526, 0.259, 1.68),
    (3.411, 0.392, None),
    (7.959, 0.294, 1.546),  # 5
    (9.272, 0.494, None),
    (3.23, 0.319, 1.621),
    (2.452, 0.331, None),
    (3.889, 0.621, 1.546),
    (-3.078, 0.622, None),  # 10
    (-2.408, 0.36, 1.546),
    (4.481, 0.528, None),
    (INF, 0.11, 1.518),
    (INF, 0.231, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11269161B2/table-5")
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
