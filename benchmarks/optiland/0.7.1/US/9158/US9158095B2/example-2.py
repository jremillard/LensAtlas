"""Miniature camera lens, 5 elements, 3.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (10.0, 0.0289, 0.0762, -0.143, 0.174),
    5: (10.0, -0.0248, -0.026, 0.0121, -0.0184),
    8: (-4.839, 0.0156, -0.0513, 0.0277, -0.00536),
    9: (-3.163, -0.0457, -0.0812, 0.0684, -0.0137),
    10: (-10.0, 0.0434, -0.0464, 0.0123, -0.00116),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.374, 0.6, 1.51),  # 1
    (INF, 0.5, 1.52),
    (INF, 0.11, 1.6),
    (3.902, 0.649, None),
    (14.528, 0.156, 1.6),  # 5
    (INF, 0.418, 1.52),
    (INF, 0.5, 1.6),
    (-2.868, 0.435, None),
    (-1.251, 0.7, 1.59),
    (-15.033, 0.25, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9158095B2/example-2")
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
