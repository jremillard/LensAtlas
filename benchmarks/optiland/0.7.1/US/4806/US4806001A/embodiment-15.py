"""Endoscope objective, 6 elements, 1 mm, f/3. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4
    1: (-1.0, 0.015726),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.3333, 0.3818, 1.883),  # 1
    (0.8893, 1.8084, None),
    (1.859, 0.9825, 1.713),
    (-3.8279, 0.0042, None),
    (INF, 0.0767, None),  # 5
    (2.725, 0.7392, 1.51633),
    (-0.7605, 0.3054, 1.80518),
    (-1.3061, 0.3156, None),
    (-1.0055, 0.229, 1.72825),
    (-2.263, 0.0552, None),  # 10
    (7.1359, 0.5346, 1.51633),
    (-8.5566, 0.7636, None),
    (INF, 0.3818, 1.51633),
    (INF, -0.095966, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-15")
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
