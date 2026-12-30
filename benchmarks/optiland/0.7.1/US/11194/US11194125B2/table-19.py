"""Miniature camera lens, 3 elements, 4.08 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1987, 0.0069669, -0.0054172, 0.09851, -0.31669, 0.57546, -0.51187, 0.18913, 0.0, 0.0),
    2: (7.9914, -0.0016236, 0.011014, -0.13186, 0.38565, -0.63021, 0.50268, -0.16002, 0.0, 0.0),
    3: (50.0, -0.32833, -0.0606, -3.6752, 10.216, 163.59, -2061.7, 9972.5, -23013.0, 20915.0),
    4: (-39.8432, 0.57321, -2.3752, 7.303, -2.0133, -133.03, 756.92, -2087.9, 2993.3, -1776.4),
    5: (-99.0, -0.064829, 0.0074466, 0.55089, -1.856, 3.802, -5.0604, 4.0427, -1.7219, 0.29596),
    6: (-11.3624, -0.15443, 0.044545, -0.14403, 0.54358, -1.2133, 1.6117, -1.2748, 0.5463, -0.096715),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0577, 0.6698, 1.53),  # 1
    (3.2937, 0.8261, None),
    (109.1388, 0.24, 1.62),
    (1.9937, 0.4977, None),
    (19.2516, 0.4205, 1.53),  # 5
    (11.9956, 0.4359, None),
    (INF, 0.21, 1.52),
    (INF, 0.4043, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11194125B2/table-19")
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
