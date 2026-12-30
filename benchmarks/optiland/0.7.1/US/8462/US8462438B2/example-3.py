"""Projection lens, 7 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, 0.054862, 0.20649, -1.1356, 1.9398, -0.0012102, -3.37, 3.5593, -1.247, 0.031014, 0.018307, 0.009221, 0.0042289),
    2: (-1.0, 0.084845, 0.0085136, 0.089855, -0.63936, 1.725, 1.6754, -7.4841, 5.4348, -0.20479, -0.1254, -0.068187, -0.034292),
    14: (0.0, 0.0, -0.06135, 0.024184, -0.093703, -0.026689, -0.026979, 0.0074923, -0.041024, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, -0.019972, 0.046385, -0.11976, -0.026628, -0.043726, 0.0098482, 0.011396, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.328, 0.15, 1.491),  # 1
    (0.99, 0.38, None),
    (6.268, 0.09, 1.5163),
    (1.27, 0.97, None),
    (INF, 0.43, None),  # 5
    (1.779, 0.31, 1.7234),
    (-5.976, 1.09, None),
    (-1.004, 0.06, 1.8052),
    (3.259, 0.03, None),
    (5.246, 0.49, 1.5163),  # 10
    (-1.165, 0.01, None),
    (2.283, 0.61, 1.4875),
    (-1.836, 0.01, None),
    (1.842, 0.3, 1.491),
    (4.428, 0.55, None),  # 15
    (INF, 1.54, 1.5163),
    (INF, -0.02225213, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462438B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
