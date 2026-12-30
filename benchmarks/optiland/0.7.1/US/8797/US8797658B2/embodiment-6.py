"""Miniature camera lens, 3 elements, 1.68 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.084  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.5208, 0.018473, 0.14489, -6.674, -59.077, 146.74, 0.0, 0.0),
    3: (-1.0, -0.839, -2.7848, 15.754, -259.28, 793.56, 0.0, 0.0),
    4: (-1.5466, -0.28422, -19.506, 244.88, -1435.1, 3182.8, 0.0, 0.0),
    5: (-0.38894, -1.7578, 10.236, -28.638, 81.284, -121.17, 83.2, 0.0),
    6: (-2.8171, -2.4503, 5.7758, -8.0951, 6.5404, -2.2106, 0.0, 0.0),
    7: (-2.4992, -1.5239, 2.9926, -3.6138, 1.8648, 0.47511, -1.0586, 0.37098),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.041, None),  # 1
    (0.856, 0.352, 1.566),
    (-8.753, 0.209, None),
    (-0.831, 0.415, 1.64),
    (-1.589, 0.176, None),  # 5
    (0.606, 0.325, 1.544),
    (0.561, 0.3, None),
    (INF, 0.15, 1.517),
    (INF, 0.223, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8797658B2/embodiment-6")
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
