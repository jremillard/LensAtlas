"""Miniature camera lens, 6 elements, 1.046 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0034492, -0.00049967, 5.9441e-05),
    4: (-0.15016, -0.024309, 0.021443, -0.013395),
    5: (0.0, -0.043367, -0.023174, 0.011021),
    6: (0.0, 0.021075, 0.00018801, 0.0024021),
    8: (0.0, 0.022758, 0.035892, -0.057876),
    9: (0.0, 0.065, -0.08375, 0.029893),
    10: (0.0, -0.11017, -0.095259, 0.058441),
    11: (0.0, -0.16209, 0.024568, -0.016469),
    12: (0.0, -0.029273, -0.017963, 0.0060867),
    13: (0.0, 0.05042, -0.01285, 0.020452),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.296, 1.3, 1.589),  # 1
    (3.5, 1.852, None),
    (50.211, 0.56, 1.544),
    (1.425, 1.219, None),
    (-3.306, 1.6, 1.64),  # 5
    (-1.856, 0.301, None),
    (INF, 0.1, None),
    (3.277, 1.235, 1.544),
    (-1.364, 0.045, None),
    (-2.021, 0.48, 1.64),  # 10
    (1.483, 0.04, None),
    (1.994, 1.455, 1.544),
    (-1.702, 0.745, None),
    (INF, 1.0, 1.5168),
    (INF, 0.504, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838178B2/table-7")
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
