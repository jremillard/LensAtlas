"""Zoom lens, 11 elements, 1 to 5.55 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d23
    1: (0.16, 1.27, 0.63, 0.887156),
    2: (1.9, 0.54, 0.45, 1.068004),
    3: (2.92, 0.11, 0.91, 0.607643),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, 0.07159, -0.02944, 0.005983),
}  # fmt: skip


def rows(d5, d10, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (10.015, 0.139, 1.78472),  # 1
        (3.705, 0.526, 1.51633),
        (-11.122, 0.021, None),
        (2.976, 0.354, 1.65844),
        (9.879, d5, None),  # 5
        (5.965, 0.086, 1.7495),
        (0.764, 0.256, None),
        (-0.933, 0.086, 1.51835),
        (1.295, 0.247, 1.84666),
        (-5.777, d10, None),  # 10
        (INF, 0.14, None),
        (3.234, 0.333, 1.6968),
        (-1.828, 0.066, None),
        (-1.392, 0.086, 1.80518),
        (-3.313, 0.016, None),  # 15
        (1.964, 0.215, 1.51633),
        (3.373, d17, None),
        (2.595, 0.086, 1.80518),
        (1.296, 0.024, None),
        (1.428, 0.462, 1.60311),  # 20
        (-1.857, 0.537, None),
        (INF, 0.645, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-9")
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
