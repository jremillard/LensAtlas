"""Projection lens, 13 elements, focal length 1, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    1: (-148.9081, 0.00025756, 0.0076571, -0.0017172, -0.00021524, 0.00014632, -1.7353e-05, -1.5775e-06, 5.2827e-07, -3.5084e-08),
    2: (-1.2324, 0.00057968, 0.0069281, -0.0022845, 5.2799e-05, 4.3642e-05, -3.6897e-06, 8.9261e-07, -2.489e-07, 1.5527e-08),
    16: (0.0, 0.0, 0.013376, 0.0, -0.00018188, 0.0, 7.8196e-05, 0.0, 0.00019514, 0.0),
    17: (0.0, 0.0, 0.015008, 0.0, -0.00034795, 0.0, -1.8341e-05, 0.0, 0.00012016, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.8689, 1.491),  # 1
    (11.6976, 1.1922, None),
    (6.5386, 0.2998, 1.80517),
    (2.9741, 2.0399, None),
    (-58.2045, 0.2498, 1.7725),  # 5
    (2.6208, 1.5989, 1.62588),
    (-3.1504, 0.2498, 1.804),
    (9.0778, 6.9389, None),
    (INF, 1.1867, None),
    (INF, 1.0501, None),  # 10
    (3.3158, 0.4803, 1.84665),
    (21.3133, 0.9708, None),
    (-6.0931, 0.1624, 1.804),
    (2.3791, 1.1644, 1.497),
    (-2.8852, 0.025, None),  # 15
    (-4.5561, 0.3741, 1.491),
    (-12.165, 0.025, None),
    (8.1243, 1.0703, 1.497),
    (-1.9828, 0.1686, 1.834),
    (4.0303, 0.9981, 1.48749),  # 20
    (-4.5083, 0.0626, None),
    (10.0221, 1.2083, 1.497),
    (-3.2706, 3.2826, None),
    (INF, 1.499, 1.835),
    (INF, 3.5351, 1.5168),  # 25
    (INF, 0.002882385, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7355799B2/example-4")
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
