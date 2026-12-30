"""Zoom lens, 9 elements, 1 to 1.46 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d18
    1: (0.648, 1.495368),
    2: (0.3715, 1.670706),
    3: (0.1268, 1.897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00975539, 0.0159788, -0.00839908, -0.000703569),
}  # fmt: skip


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (2.6088, 0.1464, 1.58913),  # 1
        (8.3383, 0.0041, None),
        (2.083, 0.0488, 1.79952),
        (0.6508, 0.3091, None),
        (13.9462, 0.0529, 1.6779),  # 5
        (1.3168, 0.1952, None),
        (1.0677, 0.1114, 1.80518),
        (1.9415, d8, None),
        (1.749, 0.2916, 1.8061),
        (-6.6348, 0.0907, None),  # 10
        (0.82, 0.1041, 1.8061),
        (2.6537, 0.0936, None),
        (-2.3505, 0.1594, 1.84666),
        (0.8293, 0.0732, None),
        (-8.5416, 0.0915, 1.51633),  # 15
        (-0.9506, 0.0041, None),
        (14.447, 0.0944, 1.51633),
        (-1.2857, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4196968A/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
