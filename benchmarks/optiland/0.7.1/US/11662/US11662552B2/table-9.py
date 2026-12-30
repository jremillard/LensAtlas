"""Telephoto lens, 7 elements, 16.2 mm, f/2.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.702, 0.000754, 9.1e-05, -1.52e-07, 1e-06, 9.92e-09),
    5: (0.0, 0.00325, 0.000108, 5e-06, -2e-06, 1.34e-07),
    6: (0.0, -0.00456, 0.00085, -5.7e-05, 3e-06, -1.02e-07),
    7: (0.0, -0.00887, 0.000502, -0.000138, 3.1e-05, -1e-06),
    8: (0.0, -0.00873, 0.000933, -0.000323, -4.8e-05, 7e-06),
    9: (0.0, -0.0113, 0.00193, -0.0004, 1.6e-05, 3.81e-08),
    10: (0.0, -0.0114, 0.000252, 0.000812, -0.000178, 1.5e-05),
    11: (0.0, -0.0108, 0.000329, 0.000771, -0.00022, 2.1e-05),
    12: (0.0, -0.0446, 0.0011, 0.000491, -0.000138, 4.49e-07),
    13: (0.0, -0.0417, 0.00328, 0.000125, -0.000104, 8e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.0, 1.5167),  # 1
    (INF, 2.0, 1.5167),
    (INF, 1.0, None),
    (4.0028904, 2.311302, 1.537),
    (-5.731393, 0.03, None),  # 5
    (-8.423958, 0.45, 1.621),
    (5.3571097, 1.193897, None),
    (6.8122096, 0.730352, 1.679),
    (-10.56266, 0.03, None),
    (-12.19519, 0.45, 1.621),  # 10
    (5.2128762, 2.537843, None),
    (16.062368, 0.45, 1.547),
    (8.9201916, 0.108879, None),
    (INF, 0.11, None),
    (INF, 5.797727, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11662552B2/table-9")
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
