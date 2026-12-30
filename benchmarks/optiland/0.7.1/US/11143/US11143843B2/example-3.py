"""Dot projector lens, 2 lenses, 3.2 mm, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.1478, -0.05491, 0.0071496, -0.48775, 0.46674, 2.228, -7.884, 6.5804),
    2: (0.7262, 0.57693, 0.75933, 17.444, -197.7, 1647.1, -4865.4, 2175.6),
    3: (15.498, 0.0017187, 0.18159, 0.50055, -1.0146, 29.928, -97.953, 317.18),
    4: (-0.0863, 0.023711, 0.018801, 0.066387, -0.17402, 0.47586, -0.48873, 0.26749),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9442, 1.1414, 1.79),  # 1
    (0.7524, 0.5309, None),
    (-2.1099, 1.2277, 1.53),
    (-0.8889, 1000.05, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11143843B2/example-3")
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
