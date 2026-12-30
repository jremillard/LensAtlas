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

POSITIONS = {  # d5, d10, d15, d23
    1: (0.14, 1.28, 0.85, 0.857393),
    2: (1.87, 0.55, 0.67, 1.041885),
    3: (2.89, 0.13, 1.13, 0.581325),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 0.03512, 0.03204, -0.07259),
}  # fmt: skip


def rows(d5, d10, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (10.107, 0.139, 1.80518),  # 1
        (3.716, 0.537, 1.51633),
        (-9.672, 0.021, None),
        (2.896, 0.354, 1.65844),
        (8.874, d5, None),  # 5
        (7.391, 0.086, 1.834),
        (0.783, 0.241, None),
        (-0.936, 0.086, 1.51823),
        (1.295, 0.247, 1.84666),
        (-4.058, d10, None),  # 10
        (INF, 0.16, None),
        (1.588, 0.483, 1.58313),
        (-1.542, 0.055, None),
        (-1.373, 0.086, 1.80518),
        (-3.883, d15, None),  # 15
        (3.986, 0.086, 1.84666),
        (1.829, 0.078, None),
        (6.766, 0.258, 1.60311),
        (-2.113, 0.016, None),
        (1.784, 0.268, 1.51633),  # 20
        (INF, 0.537, None),
        (INF, 0.645, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-12")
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
