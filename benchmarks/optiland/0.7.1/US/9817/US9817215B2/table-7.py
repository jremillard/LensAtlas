"""Miniature camera lens, 6 elements, 2.08 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (16.6, 0.145, -0.0785, 0.0366, -0.0107, -0.00244, 0.000693),
    2: (-243.0, 0.164, -0.138, -0.00479, 0.0993, -0.107, 0.0392),
    3: (0.624, -0.0768, -0.773, 1.12, -0.805, 0.845, 0.135),
    4: (5.14, -0.369, -0.975, 1.75, -2.36, -3.42, -0.851),
    6: (39.6, -0.0659, 0.0228, -1.2, 4.22, -0.114, 2.08e-08),
    7: (1.43, 0.0066, -0.482, -0.0675, 1.47, -1.7, 1.74),
    8: (5.66, 0.055, -0.787, 1.19, 1.19, -0.212, 0.426),
    9: (137.0, 0.0, -0.473, 0.729, -0.593, 0.719, -0.137),
    10: (-34.6, -0.0298, 0.0414, -0.133, 0.0911, -0.0589, 0.0384),
    11: (-0.834, 0.442, -0.492, 0.475, -0.0454, -0.123, 0.0375),
    12: (-7160.0, -0.168, 0.0706, -0.00646, -0.000234, -0.000168, 3.97e-05),
    13: (-5.43, -0.121, 0.066, -0.0287, 0.00671, -0.000801, 4.93e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-20.2, 0.442, 1.545),  # 1
    (-5.575, 0.2, None),
    (1.7, 0.229, 1.651),
    (1.467, 0.125, None),
    (INF, 0.028, None),  # 5
    (4.897, 0.415, 1.545),
    (-1.673, 0.16, None),
    (-1.912, 0.2, 1.651),
    (-10.203, 0.207, None),
    (-6.754, 0.652, 1.545),  # 10
    (-0.705, 0.368, None),
    (5.267, 0.271, 1.535),
    (0.698, 0.293, None),
    (INF, 0.11, 1.517),
    (INF, 0.35, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9817215B2/table-7")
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
