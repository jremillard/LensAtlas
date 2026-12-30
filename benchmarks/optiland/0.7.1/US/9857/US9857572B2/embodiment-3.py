"""Projection lens, 6 elements, 16.458 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.33e-06, -4.04e-08, 1.93e-10, -4.81e-13, 5.11e-16),
    2: (-0.36042, -1.4e-05, -1.58e-07, 3.71e-10, -1.55e-12, -1.84e-15),
    11: (0.0, -3.36e-05, -4.45e-08, -3.34e-10, 1.5e-12, -5.55e-15),
    12: (0.352917, -7.26e-06, -3.02e-08, -1.96e-10, 7.23e-13, -2.34e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (129.0124, 3.705238, 1.52516),  # 1
    (13.20766, 27.59851, None),
    (35.02584, 4.400845, 1.834),
    (-166.657, 11.62094, None),
    (INF, 9.265208, None),  # 5
    (-20.794, 4.128043, 1.784723),
    (24.2859, 6.783116, 1.622992),
    (-58.0064, 0.143169, None),
    (52.40851, 5.711219, 1.772499),
    (-41.6739, 0.377883, None),  # 10
    (-1196.02, 6.212418, 1.52512),
    (-29.278, 10.58329, None),
    (INF, 24.72, 1.5168),
    (INF, 0.1, None),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9857572B2/embodiment-3")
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
