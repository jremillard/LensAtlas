"""Eyepiece, 4 elements, 1 mm, f/1.99. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.0401, -16.321, -169.76, -8604.2),
    8: (0.0, -1.2482, 2.9849, -548.1, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1092, 1.51633),  # 1
    (INF, 0.0328, None),
    (INF, 0.1873, None),
    (0.5268, 0.3446, 1.816),
    (-14.211, 0.0804, None),  # 5
    (-0.9811, 0.171, 1.78472),
    (0.3197, 0.1648, None),
    (0.7936, 0.0568, 1.62004),
    (0.3089, 0.2771, 1.7725),
    (-0.6738, 0.2103, None),  # 10
    (INF, 0.1092, 1.51633),
    (INF, 0.109285, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-20")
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
