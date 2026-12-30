"""Miniature camera lens, 4 elements, 4.256 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3259, 0.018752, -0.05104, 0.12377, -0.13354, 0.056256, 0.011079, -0.01186),
    2: (6.7683, -0.0014825, 0.00044649, 0.011817, -0.033963, 0.037787, -0.028131, 0.006775),
    3: (2.5172, 0.065526, -0.29416, 1.7133, -2.6488, -2.1044, 11.07, -8.9033),
    4: (2.8462, -0.028042, 0.49982, -2.0348, 5.1222, 2.1632, -27.349, 32.299),
    5: (25.0132, -0.27561, -1.073, 7.1781, -30.89, 77.208, -103.38, 54.734),
    6: (50.0, -0.26455, 0.43708, -1.8219, 5.3347, -8.3698, 6.6714, -2.175),
    7: (50.0, -0.40948, 0.7379, -1.1939, 1.2722, -0.76319, 0.23757, -0.030083),
    8: (-99.99, -0.22991, 0.21209, -0.19481, 0.089887, -0.0099298, -0.0052622, 0.0012885),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2778, 0.7436, 1.528),  # 1
    (4.2149, 0.5099, None),
    (2.4455, 0.25, 1.528),
    (2.0473, 0.3953, None),
    (-7.2354, 0.243, 1.622),  # 5
    (38.752, 0.6982, None),
    (-32.1547, 0.37, 1.528),
    (3.8425, 0.053, None),
    (INF, 0.21, 1.517),
    (INF, 0.5, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10921557B2/table-14")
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
