"""Zoom lens, 11 elements, 1 to 5.59 mm, f/1.8 to 2.4. Optiland 0.7.1.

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
    1: (0.15, 1.31, 0.69, 0.917691),
    2: (1.89, 0.58, 0.51, 1.098894),
    3: (2.92, 0.15, 0.98, 0.626527),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, 0.07194, -0.0308, 0.01937),
}  # fmt: skip


def rows(d5, d10, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (9.693, 0.139, 1.80518),  # 1
        (3.8, 0.526, 1.51633),
        (-10.454, 0.021, None),
        (2.953, 0.354, 1.65844),
        (9.04, d5, None),  # 5
        (6.662, 0.086, 1.7495),
        (0.769, 0.257, None),
        (-0.944, 0.086, 1.51835),
        (1.295, 0.247, 1.84666),
        (-5.789, d10, None),  # 10
        (INF, 0.15, None),
        (3.885, 0.333, 1.6968),
        (-1.794, 0.063, None),
        (-1.412, 0.086, 1.80518),
        (-3.43, 0.016, None),  # 15
        (1.882, 0.215, 1.51633),
        (3.741, d17, None),
        (2.644, 0.086, 1.80518),
        (1.355, 0.024, None),
        (1.482, 0.462, 1.60311),  # 20
        (-1.97, 0.537, None),
        (INF, 0.645, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-7")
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
