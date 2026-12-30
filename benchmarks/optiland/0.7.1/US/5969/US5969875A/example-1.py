"""Projection lens, 9 elements, 25.02 mm, f/2.2. Optiland 0.7.1.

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
    3: (0.1143, 1.214e-07, 2.197e-09, -6.275e-12, 8.438e-15, -9e-18, 4.502e-21),
    17: (-2.304, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (113.11, 11.9, 1.51633),  # 1
    (-267.29, 0.2, None),
    (41.99, 3.0, 1.49171),
    (23.96, 15.97, None),
    (-45.36, 2.0, 1.6968),  # 5
    (77.27, 15.5, None),
    (719.44, 2.0, 1.6968),
    (35.11, 10.63, None),
    (60.86, 6.7, 1.84666),
    (-1926.28, 41.0, None),  # 10
    (-1394.67, 2.6, 1.84666),
    (49.85, 15.5, 1.62299),
    (-55.38, 0.2, None),
    (64.7, 7.0, 1.60311),
    (-708.4, 25.0, None),  # 15
    (INF, 59.0, None),
    (32.36, 6.5, 1.51633),
    (INF, 6.080618, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969875A/example-1")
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
