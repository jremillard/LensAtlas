"""Miniature camera lens, 6 elements, 5.24 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-71.662, 0.000884557, -0.000354166, -0.000173349, 6.81025e-05, -7.45152e-06, 0.0),
    4: (-2.1284, -0.00369081, 0.000521514, -3.09299e-05, -5.83639e-06, 0.0, 0.0),
    8: (0.0, -0.0013444, -0.000188343, 5.65682e-06, -5.79769e-07, 0.0, 0.0),
    9: (0.0, -0.00456724, 0.00166839, -0.00037775, 3.77902e-05, -1.00912e-06, -3.42926e-08),
    10: (0.0, -0.000205415, 0.00350834, -0.00103903, 0.000118593, -4.71453e-06, 0.0),
    11: (-0.2362, -0.00130444, 0.0045834, -0.00096687, 6.61906e-05, 0.0, 0.0),
    12: (-4.7629, 0.000771668, 6.53451e-05, 2.21692e-05, -2.18355e-06, 0.0, 0.0),
    13: (0.0, -0.00930528, 0.000227081, 9.16248e-06, 2.88449e-06, -7.4193e-07, 3.07218e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.464, 0.84, 1.51633),  # 1
    (3.265, 0.73, None),
    (11.502, 1.61, 1.6379),
    (8.15, 0.22, None),
    (INF, 0.38, None),  # 5
    (52.755, 4.0, 1.804),
    (-6.185, 0.35, None),
    (4.335, 2.26, 1.535),
    (-8.488, 0.1, None),
    (-14.146, 0.75, 1.6379),  # 10
    (3.967, 1.55, None),
    (3.549, 2.21, 1.535),
    (5.456, 0.42, None),
    (INF, 0.5, 1.5168),
    (INF, 1.074705, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10131278B2/example-1")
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
