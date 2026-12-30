"""Infrared lens, 4 elements, 1.715 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.086  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.12759, -0.015372, -1.648, 21.134, -118.5, 298.92, -288.63),
    4: (-13.726, 0.041477, -1.6268, 5.4651, -7.2308, 0.075183, 0.19301),
    5: (3.7951, -0.34471, -4.633, 23.093, -49.387, 71.169, -51.32),
    6: (-0.82829, 0.18508, -4.0546, 22.044, -42.706, 33.675, -6.1222),
    7: (-0.25192, 1.3182, -9.6431, 53.226, -131.76, 157.05, -73.825),
    8: (-1.903, 0.53644, -3.5034, 8.6254, -11.159, 7.7735, -2.2548),
    9: (-24.45, -0.51493, -0.54604, 1.8718, -1.5913, 0.59132, -0.083992),
    10: (-4.3385, -0.41283, 0.4094, -0.34965, 0.16728, -0.036484, 0.0025412),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.084, None),  # 1
    (INF, -0.084, None),
    (1.209, 0.413, 1.5275),
    (6.778, 0.253, None),
    (-2.035, 0.498, 1.6157),  # 5
    (-0.642, 0.033, None),
    (-0.729, 0.45, 1.5275),
    (-0.819, 0.031, None),
    (1.295, 0.335, 1.5275),
    (0.525, 0.673, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10288851B2/embodiment-4")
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
