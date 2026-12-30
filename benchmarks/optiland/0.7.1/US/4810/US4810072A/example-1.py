"""Zoom lens, 11 elements, 29 to 67.8 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19, d20, d23
    1: (28.532, 0.104, 1.54, 35.127236),
    2: (9.264, 5.859, 9.54, 35.106963),
    3: (1.022, 11.614, 17.54, 35.084602),
}

ASPHERES = {  # surface: K, A4, A6
    19: (0.0, -1.25144e-06, -1.97423e-08),
}  # fmt: skip


def rows(d8, d19, d20, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (57.1, 5.0, 1.60311),  # 1
        (-464.79, 0.12, None),
        (1373.26, 1.75, 1.804),
        (19.05, 5.5, None),
        (-3259.04, 1.36, 1.804),  # 5
        (52.83, 2.36, None),
        (30.66, 2.73, 1.80518),
        (92.38, d8, None),
        (28.25, 2.9, 1.6968),
        (235.1, 1.5, None),  # 10
        (INF, 0.45, None),
        (25.19, 2.8, 1.6968),
        (113.27, 0.12, None),
        (22.26, 2.7, 1.60311),
        (36.19, 1.56, None),  # 15
        (-105.64, 2.69, 1.84666),
        (15.7, 2.08, None),
        (116.71, 2.49, 1.71736),
        (-30.33, d19, None),
        (INF, d20, None),  # 20
        (-66.953, 1.2, 1.804),
        (97.621, 4.0, 1.54072),
        (-39.134, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810072A/example-1")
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
