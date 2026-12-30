"""Miniature camera lens, 6 elements, 2.49 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 0.1136, 0.1077, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.02267, -0.1885, -0.01118, -0.5695, 0.0, 0.0, 0.0),
    5: (0.0, -0.003544, -0.6393, 1.25, -1.171, 0.0, 0.0, 0.0),
    6: (0.0, -0.2786, -0.5026, 1.052, -0.4037, 0.0, 0.0, 0.0),
    7: (0.0, -0.1208, 0.2236, -0.2748, 0.2297, 0.0, 0.0, 0.0),
    8: (0.0, 0.1646, 0.01476, -0.1637, 0.06415, 0.0, 0.0, 0.0),
    9: (0.0, 0.2133, -0.1791, -0.07378, 0.1547, -0.09141, 0.02731, -0.003602),
    10: (0.0, -0.2197, 0.1323, -0.2406, 0.3001, -0.1862, 0.05886, -0.007962),
    11: (0.0, -0.07109, -0.1297, 0.1145, -0.03423, -0.007412, 0.00525, -0.0006378),
    12: (0.0, -0.0234, -0.05176, 0.06059, -0.02193, -0.002752, 0.002855, -0.0003937),
    13: (0.0, -0.1954, 0.06462, -0.01396, 0.00125, -0.000584, 0.0002932, -4.443e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.0, 0.285, 1.5371),  # 1
    (3.338, 0.522, None),
    (INF, 0.0, None),
    (7.314, 0.468, 1.5371),
    (-1.843, 0.087, None),  # 5
    (11.443, 0.564, 1.5371),
    (-1.239, 0.029, None),
    (-248.289, 0.249, 1.6689),
    (2.077, 0.538, None),
    (2.482, 0.341, 1.5371),  # 10
    (1.742, 0.166, None),
    (3.579, 0.325, 1.6689),
    (2.013, 0.16, None),
    (INF, 0.21, 1.5187),
    (INF, 0.469, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11442247B2/table-9")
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
