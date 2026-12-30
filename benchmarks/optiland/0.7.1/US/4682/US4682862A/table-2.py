"""Projection lens for a television tube, 77.924 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 2.927e-07, -6.863e-11, 9.849e-15, 4.401e-17, -9.027e-20, 2.604e-23),
    4: (-1.0, -1.624e-08, 1.59e-10, 1.198e-14, -9.038e-17, 7.838e-20, -2.252e-23),
    7: (0.0, 6.845e-08, -1.19e-10, 5.78e-14, 1.194e-17, -4.058e-20, -2.035e-23),
    8: (0.01, 1.314e-06, 3.353e-10, -1.95e-13, 2.161e-16, -1.36e-20, -4.671e-23),
    9: (0.01, -2.348e-06, 4.829e-09, -6.467e-12, 3.178e-15, 1.046e-18, -9.57e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (75.46, 8.0, 1.492),  # 1
    (117.428, 29.197, None),
    (-57.367, 5.5, 1.492),
    (-88.787, 0.5, None),
    (54.965, 24.5, 1.517),  # 5
    (-380.635, 3.387, None),
    (132.636, 10.0, 1.492),
    (-160.23, 38.628, None),
    (-35.186, 2.0, 1.492),
    (INF, 7.202097, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682862A/table-2")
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
