"""Projection lens, 9 elements, 25.68 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.07184, -4.873e-08, 2.024e-09, -4.224e-12, 1.956e-15, 6.161e-19, -2.087e-21),
    17: (-2.304, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (93.07, 13.45, 1.51633),  # 1
    (-276.19, 0.2, None),
    (40.68, 2.5, 1.51633),
    (24.91, 15.54, None),
    (-44.69, 2.0, 1.60311),  # 5
    (39.17, 24.07, None),
    (2312.97, 2.0, 1.72),
    (42.57, 6.41, None),
    (58.23, 7.21, 1.84666),
    (-1483.94, 33.2, None),  # 10
    (-563.75, 2.2, 1.84666),
    (51.81, 15.57, 1.60311),
    (-52.61, 0.2, None),
    (67.19, 8.05, 1.60311),
    (-260.05, 25.0, None),  # 15
    (INF, 59.0, None),
    (30.46, 6.5, 1.51633),
    (INF, 5.842377, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969875A/example-2")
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
