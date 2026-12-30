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
    4: (0.0, -0.079526, 0.55132),
    8: (0.0, -2.271, -27.438),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1278, 1.51633),  # 1
    (INF, 0.0383, None),
    (INF, 0.1278, None),
    (0.4931, 0.3834, 1.7725),
    (-1.8279, 0.0414, None),  # 5
    (-0.7719, 0.1655, 1.78472),
    (0.2936, 0.0675, None),
    (0.7293, 0.1192, 1.4645),
    (0.3209, 0.3175, 1.72),
    (-0.67, 0.1917, None),  # 10
    (INF, 0.1278, 1.51633),
    (INF, 0.0639879, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-7")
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
