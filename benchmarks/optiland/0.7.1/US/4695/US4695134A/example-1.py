"""Camera lens, 4 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, 0.000486071, -7.74502e-06, -3.72917e-07, -7.22408e-08, 8.76563e-10, 3.11453e-10, -1.52559e-11, 1.29812e-13, 3.80984e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.61, 9.9, 1.7725),  # 1
    (89.05, 3.14, None),
    (-312.89, 4.37, 1.72825),
    (28.09, 5.45, None),
    (70.58, 6.83, 1.8061),  # 5
    (-59.52, 0.56, None),
    (-123.1, 2.18, 1.58267),
    (180.43, 3.61, None),
    (INF, 69.61257, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4695134A/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
