"""Endoscope objective, 6 elements, 1 mm, f/3.01. Optiland 0.7.1.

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
    1: (-1.0, 0.01286),
    12: (0.0, 0.029866),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.0922, 0.3901, 1.883),  # 1
    (0.932, 1.8376, None),
    (1.9116, 0.9886, 1.713),
    (-3.8101, 0.0043, None),
    (INF, 0.08, None),  # 5
    (2.9288, 0.7605, 1.51633),
    (-0.7899, 0.3121, 1.80518),
    (-1.3346, 0.3051, None),
    (-1.0142, 0.234, 1.72825),
    (-2.2485, 0.0564, None),  # 10
    (6.3079, 0.5462, 1.51633),
    (-6.205, 0.7803, None),
    (INF, 0.3901, 1.51633),
    (INF, -0.093522, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-18")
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
