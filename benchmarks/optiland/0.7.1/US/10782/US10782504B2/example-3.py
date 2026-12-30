"""Miniature camera lens, 6 elements, 4.326 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0659, -0.0118, -0.001, -0.0182, 0.0223, -0.0187, 0.0093, -0.0018),
    2: (-1.9795, -0.0359, -0.012, 0.0184, -0.018, 0.0168, -0.0064, 0.0008),
    3: (-2.2607, -0.0172, -0.0018, -0.0044, 0.0151, -0.0059, -0.0002, -0.0001),
    4: (-44.3319, 0.0687, -0.3343, 0.5323, -0.5127, 0.3004, -0.0984, 0.0136),
    6: (31.2128, 0.0053, -0.2074, 0.3002, -0.2182, 0.0773, -0.0036, -0.0037),
    7: (-8.7788, 0.0042, 0.0373, -0.0956, 0.1311, -0.0793, 0.0174, 0.0018),
    8: (0.0, -0.0299, -0.0554, 0.2747, -0.5854, 0.7101, -0.5035, 0.1942),
    9: (0.0, -0.0796, -0.0012, 0.0898, -0.1307, 0.1029, -0.0444, 0.0097),
    10: (-5.9984, -0.0478, 0.0026, -0.03, 0.028, -0.0164, 0.006, 0.0),
    11: (-49.3158, 0.0237, -0.0337, 0.0029, 0.0045, -0.0027, 0.0008, 0.0),
    12: (-10.2282, -0.3072, 0.1406, -0.0297, 0.0012, 0.0009, -0.0002, 0.0),
    13: (-5.1695, -0.202, 0.1169, -0.0527, 0.0169, -0.0035, 0.0004, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.2, 0.5155, 1.546),  # 1
    (4.8584, 0.2492, None),
    (4.3005, 0.5673, 1.546),
    (-5.7401, 0.02, None),
    (INF, 0.0, None),  # 5
    (7.2235, 0.24, 1.667),
    (2.3524, 0.5225, None),
    (83.6139, 0.427, 1.656),
    (-65.535, 0.3574, None),
    (3.0298, 0.4967, 1.656),  # 10
    (3.1564, 0.3141, None),
    (1.5205, 0.3902, 1.537),
    (1.0851, 0.2201, None),
    (INF, 0.21, 1.518),
    (INF, 0.6535, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10782504B2/example-3")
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
