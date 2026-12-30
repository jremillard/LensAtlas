"""Wide-angle lens, 4 elements, 1.38 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.023881, -0.010376, 0.0023068, -0.00030035, 2.3028e-05, -9.5925e-07, 1.6728e-08),
    2: (-1.1059, 0.05558, 0.067232, -0.1539, 0.12259, -0.053244, 0.011872, -0.0010351),
    3: (-67.5639, -0.060199, 0.012438, -0.036378, 0.070939, -0.047642, 0.014781, -0.0018372),
    4: (0.0, -0.055698, 0.24854, -0.95137, 2.3584, -3.0815, 2.0701, -0.53969),
    6: (18.6778, -0.063203, 0.076266, -0.14136, 0.15507, -0.099525, 0.037971, -0.0065824),
    7: (-1.4392, -0.060869, 0.018807, -0.023483, 0.011263, 0.0024715, -0.0046087, 0.0012545),
    8: (-0.0393, -0.038045, 0.015354, -0.011502, 0.0046124, -0.0010751, 0.00012745, -5.5876e-06),
    9: (0.0, 0.09211, -0.050657, 0.02342, -0.0082491, 0.0018216, -0.00022155, 1.1284e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.4282, 0.8065, 1.53),  # 1
    (1.1723, 1.3243, None),
    (11.0338, 0.5, 1.62),
    (12.495, 0.2807, None),
    (INF, 0.2205, None),  # 5
    (6.5175, 1.4029, 1.53),
    (-1.8609, 0.7661, None),
    (2.4306, 2.0, 1.53),
    (2012.694, 0.6743, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.3759, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11269159B2/embodiment-1")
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
