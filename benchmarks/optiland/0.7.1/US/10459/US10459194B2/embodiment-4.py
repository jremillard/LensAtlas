"""Infrared projection lens, 4 elements, 4.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.88505, -0.031652, 0.0028551, 0.043129, -0.18161, 0.0, 0.0),
    4: (-42.96, 0.19349, -0.046447, -0.23073, 0.031149, 0.0, 0.0),
    5: (11.819, 0.39062, -0.33693, 2.1257, -3.8528, 3.706, 0.0),
    6: (-8.3987, 0.094515, -1.0861, 8.0517, -11.576, 2.3601, 0.0),
    7: (-3.5142, -2.7674, 11.256, 26.507, -531.41, 1321.4, 517.95),
    8: (-14.382, 6.7752, -54.368, 675.06, -4391.2, 11235.0, -9190.3),
    9: (48.232, 0.16746, -1.2985, 6.6627, -12.881, 6.2733, 0.0),
    10: (-0.60709, -0.21341, 1.5185, -8.3326, 17.484, -14.008, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.188, None),  # 1
    (INF, -0.188, None),
    (1.25, 0.598, 1.6809),
    (-2.107, 0.031, None),
    (2.738, 0.33, 1.6112),  # 5
    (0.881, 0.487, None),
    (-1.123, 0.231, 1.6112),
    (0.575, 0.52, None),
    (-5.86, 0.64, 1.6112),
    (-0.774, 0.499, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10459194B2/embodiment-4")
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
