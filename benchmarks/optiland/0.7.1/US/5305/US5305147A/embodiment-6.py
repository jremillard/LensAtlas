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
    4: (0.0, -0.077444, 0.33039),
    8: (0.0, -1.2277, -0.74199),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1278, 1.51633),  # 1
    (INF, 0.0383, None),
    (INF, 0.1278, None),
    (0.4975, 0.3835, 1.757),
    (-1.8061, 0.0343, None),  # 5
    (-0.8683, 0.176, 1.78472),
    (0.2846, 0.068, None),
    (0.6002, 0.1428, 1.4645),
    (0.3338, 0.3576, 1.7859),
    (-0.9437, 0.1917, None),  # 10
    (INF, 0.1278, 1.51633),
    (INF, 0.0493525, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-6")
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
