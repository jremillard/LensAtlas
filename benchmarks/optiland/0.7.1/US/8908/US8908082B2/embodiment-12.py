"""Miniature camera lens, 3 elements, 3.02 mm, f/3.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (2.4378784, -0.019881516, -0.17597595, 1.0469151, -5.4164721, 6.6086397, 13.162915, -38.894532, 23.646319),
    3: (-0.999992980174, 0.1966576, -1.0271138, 2.248982, -4.3284795, 7.0373055, -15.434794, 21.385922, -11.675751),
    4: (-9.1491126, -0.082370032, -0.097205247, -0.079858599, -0.15147781, 0.078523296, 0.67552462, 0.68483699, -2.0011078),
    5: (-19.424038, 0.12203629, -2.7300511, 6.8890059, -6.1695268, -0.30725066, 2.8950618, 1.880366, -2.4652304),
    6: (-251.00001, 1.6670405, -7.0105523, 10.372272, -6.2987924, -0.018315011, 1.0306667, 0.47162044, -0.38498325),
    7: (-3.9546863, -0.038766876, -1.4093744, 3.0127377, -2.7991767, 1.167035, -0.046766719, -0.1215835, 0.028562847),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.02, None),  # 1
    (1.489, 0.777, 1.53156),
    (-4.722, 0.287, None),
    (-1.475, 0.485, 1.605957),
    (-1.657, 0.34, None),  # 5
    (1.461, 0.485, 1.53156),
    (0.673, 0.965, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8908082B2/embodiment-12")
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
