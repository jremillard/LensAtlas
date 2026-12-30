"""Miniature camera lens, 6 elements, 4.306 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0, -0.019, 0.024, -0.021, 0.0),
    2: (0.0, -0.052, 0.144, -0.165, 0.053, 0.0),
    3: (0.0, -0.18, 0.353, -0.356, 0.148, -0.009),
    4: (0.0, -0.186, 0.281, -0.238, 0.086, 0.0),
    5: (0.0, -0.031, -0.007, -0.002, -0.004, 0.0),
    6: (0.0, -0.009, -0.006, -0.004, 0.0, 0.0),
    7: (0.0, -0.074, 0.033, 0.006, -0.006, 0.0),
    8: (0.0, -0.067, 0.043, -0.015, 0.001, 0.0),
    9: (-4.386, -0.047, 0.058, -0.034, 0.011, -0.002),
    10: (-3.416, -0.094, 0.069, -0.032, 0.011, -0.001),
    11: (0.0, -0.038, -0.001, -0.004, -0.001, 0.0),
    12: (-6.557, -0.042, 0.009, -0.002, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.9483, 0.649, 1.547),  # 1
    (-11.5949, 0.105, None),
    (4.1658, 0.3, 1.639),
    (1.6978, 0.32, None),
    (107.8343, 0.3, 1.639),  # 5
    (48.3653, 0.1, None),
    (19.1725, 0.401, 1.547),
    (263.362, 0.399, None),
    (-2.5449, 0.72, 1.547),
    (-0.9846, 0.1, None),  # 10
    (7.9794, 0.682, 1.547),
    (1.1624, 0.326, None),
    (INF, 0.3, 1.519),
    (INF, 0.848, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9348112B2/embodiment-1")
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
