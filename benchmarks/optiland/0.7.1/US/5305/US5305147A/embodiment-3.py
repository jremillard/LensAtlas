"""Eyepiece, 3 elements, 1 mm, f/2.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.10359, 2.5947, 0.0),
    8: (0.0, -0.82089, 5.5043, -164.72),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1171, 1.51633),  # 1
    (INF, 0.0351, None),
    (INF, 0.1171, None),
    (0.4435, 0.2026, 1.6968),
    (-1.6836, 0.0229, None),  # 5
    (-0.8947, 0.2566, 1.5927),
    (0.2588, 0.3196, None),
    (0.3883, 0.3512, 1.7725),
    (1.5162, 0.1756, None),
    (INF, 0.1171, 1.51633),  # 10
    (INF, 0.0334861, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-3")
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
