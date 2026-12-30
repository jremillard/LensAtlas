"""Infrared lens for driver monitoring with a glass front lens and two plastic lenses, 3 elements, 3.54 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-4.813, -0.119, -0.078, 0.089, 0.037, -0.028),
    5: (-4.472, -0.27, 0.244, -0.197, 0.109, -0.02),
    6: (-2.29, -0.193, 0.102, -0.03, 0.00396, -0.000167),
    7: (-4.316, -0.1, 0.039, -0.01, 0.00115, -4.92e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.15, None),  # 1
    (2.304, 1.2, 1.7158),
    (6.706, 0.77, None),
    (-1.774, 0.85, 1.5354),
    (-1.069, 0.14, None),  # 5
    (2.044, 0.5, 1.5354),
    (1.05, 0.5, None),
    (INF, 0.3, 1.508),
    (INF, 0.28, None),
    (INF, 0.4, 1.508),  # 10
    (INF, 0.125, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11579409B2/embodiment-2")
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
