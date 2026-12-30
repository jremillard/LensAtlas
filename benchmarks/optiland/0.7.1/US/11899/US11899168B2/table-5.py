"""Miniature camera lens, 3 elements, 4.22 mm, f/2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0649, 0.00696, 0.0325, -0.779, 4.19, -14.7, 30.7, -38.6, 26.7, -7.82),
    2: (18.8187, -0.424, 0.639, -13.8, 79.9, -235.0, 407.0, -425.0, 248.0, -62.7),
    3: (74.763, -0.0977, 1.3, -17.1, 95.9, -284.0, 495.0, -512.0, 286.0, -65.1),
    4: (-47.7342, 0.297, 0.785, -6.52, 45.8, -193.0, 523.0, -890.0, 871.0, -371.0),
    5: (-96.646, -2.48, 16.5, -87.5, 309.0, -726.0, 1110.0, -1070.0, 582.0, -138.0),
    6: (99.0, -0.291, 0.596, -1.47, 2.34, -2.41, 1.59, -0.654, 0.152, -0.0154),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2988, 0.8132, 1.55),  # 1
    (4.0298, 0.0607, None),
    (8.7303, 0.2513, 1.65),
    (10.8686, 1.3741, None),
    (-1.4503, 0.6864, 1.54),  # 5
    (-4543.3929, 0.2447, None),
    (INF, 0.21, 1.52),
    (INF, 0.2673, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11899168B2/table-5")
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
