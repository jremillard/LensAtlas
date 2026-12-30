"""Miniature camera lens, 6 elements, 1.048 mm, f/2.05. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.025337, -0.0039612, 0.00017028, 7.7648e-06),
    4: (0.0, -0.017847, 0.023363, -0.020352, -0.0004556),
    5: (0.0, -0.049349, -0.0063288, 0.010901, -0.0025169),
    6: (0.0, -0.023074, 0.023302, -0.011656, 0.0026173),
    8: (0.0, -0.018412, -0.0020419, 0.0053346, -0.0046833),
    9: (0.0, 0.039091, -0.003031, 0.0019674, -0.00020242),
    10: (0.0, -0.017708, 0.021824, -0.027829, 0.010107),
    11: (0.0, -0.013145, -0.0045882, 0.00025473, -0.00030241),
    12: (0.0, -0.0014777, 0.0023169, -3.2644e-05, 0.00022501),
    13: (0.0, 0.059591, 0.016109, -0.0028316, 0.0014747),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.6, 1.3, 1.589),  # 1
    (3.728, 1.219, None),
    (150.536, 0.8, 1.544),
    (1.501, 1.219, None),
    (-3.581, 1.5, 1.64),  # 5
    (-2.577, 0.475, None),
    (INF, 0.635, None),
    (2.208, 1.25, 1.544),
    (-1.606, 0.147, None),
    (-1.959, 0.7, 1.64),  # 10
    (2.71, 0.115, None),
    (2.691, 1.25, 1.544),
    (-1.901, 0.67, None),
    (INF, 1.0, 1.5168),
    (INF, 0.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838178B2/table-1")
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
