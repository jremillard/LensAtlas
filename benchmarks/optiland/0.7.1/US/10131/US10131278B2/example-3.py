"""Miniature camera lens, 6 elements, 5.23 mm. Optiland 0.7.1.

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
    3: (-66.6899, 0.000806, -0.0003689, -0.000154536, 6.42209e-05, -7.45152e-06, 0.0),
    4: (-1.92601, -0.00365331, 0.000538174, -1.44496e-05, -1.1533e-05, 0.0, 0.0),
    8: (0.0, -0.0013875, -0.000192842, 5.91015e-06, -5.4832e-07, 0.0, 0.0),
    9: (0.0, -0.0045331, 0.0016749, -0.000377324, 3.78591e-05, -1.0161e-06, -3.3731e-08),
    10: (0.0, -0.000180315, 0.00350545, -0.00103919, 0.000118993, -4.72691e-06, 0.0),
    11: (-0.27824, -0.00141101, 0.00456062, -0.000964981, 6.63678e-05, 0.0, 0.0),
    12: (-4.87874, 0.000634, 8.44804e-05, 2.19771e-05, -2.26815e-06, 0.0, 0.0),
    13: (0.0, -0.00920714, 0.000231367, 9.39952e-06, 2.94167e-06, -7.46495e-07, 3.06328e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.851, 1.25, 1.51633),  # 1
    (2.938, 0.76, None),
    (11.393, 1.54, 1.6379),
    (7.838, 0.22, None),
    (INF, 0.4, None),  # 5
    (INF, 3.96, 1.804),
    (-5.708, 0.1, None),
    (4.319, 2.25, 1.535),
    (-8.156, 0.1, None),
    (-13.129, 0.75, 1.6379),  # 10
    (3.963, 1.52, None),
    (3.579, 2.15, 1.535),
    (5.671, 0.42, None),
    (INF, 0.5, 1.5168),
    (INF, 1.072882, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10131278B2/example-3")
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
