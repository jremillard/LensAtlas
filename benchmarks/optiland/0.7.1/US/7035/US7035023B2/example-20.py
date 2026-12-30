"""Miniature camera lens, 4 elements, 4.477 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-22.9271, 0.212657, -0.497671, 0.576067, -0.596599),
    3: (-0.922112, -0.185746, 0.060955, -0.0836343, 0.00544753),
    4: (-0.767404, -0.0404114, 0.562222, -0.651192, 0.362743),
    5: (-26.0203, -0.11297, 0.230159, -0.135806, 0.0344147),
    6: (8.72949, 0.0884236, -0.154275, 0.112406, -0.0415953),
    7: (-20.1151, 0.052831, -0.056275, 0.0183877, -0.00296462),
    8: (-0.98208, -0.020881, 0.00349537, -0.000320603, 1.22336e-05),
    9: (-45.6042, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (2.197, 1.06, 1.5247),
    (-1.513, 0.3, None),
    (-0.776, 0.7, 1.58306),
    (-2.82, 0.24, None),  # 5
    (-3.474, 0.7, 1.5247),
    (-3.335, 0.1, None),
    (2.675, 1.13, 1.5247),
    (4.125, 1.71, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-20")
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
