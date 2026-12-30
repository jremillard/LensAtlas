"""Camera lens, 8 elements, 6 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.82391, 0.000151453, -8.03748e-06, 2.33697e-07, -1.16222e-08),
    14: (-26.92849, 9.33931e-05, -1.79865e-05, 3.06532e-07, -3.57164e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.915, 1.2, 1.497),  # 1
    (6.474, 2.28, None),
    (10.587, 1.27, 1.51633),
    (5.0, 11.43, None),
    (17.508, 3.51, 1.691),  # 5
    (-33.849, 5.11, None),
    (INF, 3.05, None),
    (39.197, 3.05, 1.497),
    (-8.187, 0.8, 1.7847),
    (-29.42, 0.1, None),  # 10
    (14.787, 0.8, 1.72825),
    (10.565, 2.82, 1.691),
    (-33.173, 2.4, None),
    (17.744, 1.0, 1.51633),
    (16.286, 5.38, None),  # 15
    (INF, 1.24, 1.5168),
    (INF, 0.604735, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8018663B2/example-1")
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
