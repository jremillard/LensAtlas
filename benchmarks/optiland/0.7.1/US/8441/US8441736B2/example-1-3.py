"""Projection lens, 5 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.19194, 0.060434, -1.003, 1.9532, -0.019676, -3.3435, 3.5254, -1.239, 0.024894, 0.014104, 0.0069466, 0.0031683),
    2: (-1.0, -0.1797, 0.024397, -0.091191, -0.64031, 1.9674, 1.7963, -7.5185, 5.2246, -0.30912, -0.18222, -0.095546, -0.046555),
    8: (0.0, 0.0, -0.038362, -0.016484, 0.047312, 0.046392, 0.015065, -0.016922, -0.030579, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, 0.059667, 0.075026, -0.041998, 0.0013128, 0.065687, 0.07574, 0.054662, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.825, 0.15, 1.491),  # 1
    (0.555, 1.36, None),
    (INF, 0.58, None),
    (3.403, 0.28, 1.7995),
    (-3.679, 1.46, None),  # 5
    (-1.513, 0.06, 1.8052),
    (2.492, 0.03, None),
    (3.146, 0.42, 1.6779),
    (-1.415, 0.01, None),
    (4.844, 0.76, 1.4875),  # 10
    (-1.292, 0.59, None),
    (INF, 1.54, 1.5163),
    (INF, -0.01256913, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8441736B2/example-1-3")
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
