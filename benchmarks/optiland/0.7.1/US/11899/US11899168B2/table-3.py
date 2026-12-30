"""Miniature camera lens, 3 elements, 4.19 mm, f/2.54. Optiland 0.7.1.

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
    1: (-1.0104, 0.0179, -0.138, 0.659, -2.78, 6.42, -9.24, 7.51, -2.97, 0.349),
    2: (18.9704, -0.463, 1.05, -16.9, 90.1, -246.0, 390.0, -362.0, 181.0, -36.8),
    3: (-99.0, -0.151, 1.52, -17.6, 93.3, -257.0, 403.0, -349.0, 138.0, -9.75),
    4: (99.0, 0.225, 0.992, -7.62, 51.8, -210.0, 536.0, -850.0, 775.0, -311.0),
    5: (-77.7011, -1.75, 8.8, -39.8, 126.0, -274.0, 404.0, -383.0, 211.0, -51.7),
    6: (-99.0, -0.383, 0.812, -1.84, 2.8, -2.87, 1.94, -0.839, 0.21, -0.0231),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3048, 0.82, 1.55),  # 1
    (4.0582, 0.0627, None),
    (3446.9725, 0.2635, 1.65),
    (-39.602, 1.3902, None),
    (-1.6982, 0.6049, 1.54),  # 5
    (14.0395, 0.272, None),
    (INF, 0.21, 1.52),
    (INF, 0.2968, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11899168B2/table-3")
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
