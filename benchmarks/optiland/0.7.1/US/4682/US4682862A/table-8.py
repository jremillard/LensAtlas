"""Projection lens for a television tube, 98.82 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.429e-07, -2.2e-10, -3.848e-14, 4.231e-18, 1.711e-21, 9.494e-26),
    2: (0.0, -1.855e-07, -2.64e-10, -1.504e-14, 1.099e-17, 8.605e-22, 5.953e-27),
    5: (-1.0, 4.228e-08, -3.414e-10, 3.82e-14, 2.441e-17, -2.225e-22, -5.386e-24),
    6: (0.0, 2.867e-07, -2.947e-10, -6.147e-15, 3.124e-17, 8.326e-21, -3.545e-24),
    7: (0.0, -2.38e-07, -4.064e-10, -1.984e-13, 8.141e-17, 4.93e-20, -1.849e-24),
    8: (0.01, 6.554e-08, -1.887e-10, -2.269e-13, 3.254e-17, 5.569e-20, -9.428e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (89.286, 13.465, 1.492),  # 1
    (128.606, 42.13, None),
    (79.674, 25.0, 1.589),
    (-196.859, 0.129, None),
    (140.851, 9.618, 1.492),  # 5
    (102.345, 17.426, None),
    (2062.61, 13.465, 1.492),
    (-591.273, 34.784, None),
    (-45.51, 6.0, 1.527),
    (-52.168, 7.0, 1.412),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682862A/table-8")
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
