"""Projection lens, 6 elements, 1 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 1.994, -2.7765, 1.7066, 0.2464, -0.87277, -0.36867, 1.1078),
    2: (0.0, 2.553, -2.3843, 1.5331, 3.0269, 2.0982, 0.11223, -2.7085),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-59.684, 0.25, 1.491),  # 1
    (0.899, 0.07, None),
    (0.713, 0.54, 1.8467),
    (1.084, 0.08, None),
    (INF, 0.14, None),  # 5
    (-0.754, 0.32, 1.8467),
    (2.068, 0.39, 1.744),
    (-0.943, 0.01, None),
    (4.951, 0.23, 1.623),
    (-1.959, 0.01, None),  # 10
    (1.546, 0.24, 1.623),
    (INF, 0.19, None),
    (INF, 1.49, 1.8467),
    (INF, 0.08, 1.5163),
    (INF, 0.004339862, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9285564B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
