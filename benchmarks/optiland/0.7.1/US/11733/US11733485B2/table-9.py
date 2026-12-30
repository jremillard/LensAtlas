"""Miniature camera lens, 4 elements, 1.74 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-9.2194, 0.0059267, 0.1203, -0.096993, 0.72197),
    2: (-7.9314, -0.22017, 1.5093, -4.1724, 7.1253),
    3: (-99.0, -0.13687, -0.33845, 0.0, 0.0),
    4: (-17.4651, -0.64708, -0.030846, 1.979, -6.714),
    6: (-4.304, 0.093049, 0.58262, 0.97251, -1.7735),
    7: (-6.4178, -0.21329, 0.84329, 0.0, 0.0),
    8: (-4.4469, -0.072495, 0.34935, -1.591, 1.3958),
    9: (-2.3809, -0.15055, 0.36264, -1.1311, 0.88684),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.7747, 0.6148, 1.54),  # 1
    (-0.9387, 0.03, None),
    (3.8326, 0.3029, 1.66),
    (1.3702, 0.0839, None),
    (INF, 0.1578, None),  # 5
    (-0.4651, 0.3, 1.66),
    (-0.9232, 0.03, None),
    (0.6603, 0.4885, 1.54),
    (2.0478, 0.8468, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 2.8652, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11733485B2/table-9")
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
