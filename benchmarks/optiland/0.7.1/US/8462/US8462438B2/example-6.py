"""Projection lens, 7 elements, 1 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (0.0, -0.074248, 0.37814, -0.83593, 1.0884, -0.097686, -0.83277, -0.5004, 0.60759, 1.3235, 0.36375, -1.801, 0.19811),
    4: (0.0, -0.044189, -0.082934, 0.47448, -1.1938, 0.29354, 1.046, 0.20304, -1.7565, -2.3074, 1.9797, 8.5076, -8.9165),
    14: (0.0, 0.0, 0.0053354, -0.097769, 0.087823, -0.004184, -0.041648, -0.024721, 0.053141, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, 0.031353, -0.055499, -0.0099458, 0.079058, -0.047854, -0.027337, 0.049334, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.121, 0.09, 1.5163),  # 1
    (0.94, 0.3, None),
    (2.313, 0.13, 1.491),
    (0.944, 1.22, None),
    (INF, 0.09, None),  # 5
    (1.651, 0.25, 1.7234),
    (-11.73, 1.28, None),
    (-0.927, 0.05, 1.7847),
    (3.208, 0.02, None),
    (4.381, 0.45, 1.5163),  # 10
    (-1.163, 0.01, None),
    (3.25, 0.46, 1.5163),
    (-1.872, 0.01, None),
    (1.967, 0.42, 1.491),
    (-29.83, 0.56, None),  # 15
    (INF, 1.54, 1.5163),
    (INF, -0.009842326, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462438B2/example-6")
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
