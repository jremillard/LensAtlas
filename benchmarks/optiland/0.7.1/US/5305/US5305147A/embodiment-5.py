"""Eyepiece, 4 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, -0.083406, -0.71059),
    8: (0.0, -1.3175, -3.5536),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1278, 1.51633),  # 1
    (INF, 0.0383, None),
    (INF, 0.1278, None),
    (0.5754, 0.3022, 1.6516),
    (-0.9433, 0.0271, None),  # 5
    (-0.7932, 0.1897, 1.72342),
    (0.5357, 0.1856, None),
    (0.7151, 0.181, 1.6425),
    (-0.3711, 0.3834, 1.53256),
    (-1.1241, 0.1917, None),  # 10
    (INF, 0.1278, 1.51633),
    (INF, 0.0640264, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-5")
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
