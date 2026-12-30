"""Zoom lens, 8 elements, 1 to 5.56 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (0.17, 1.87, 1.13, 1.002145),
    2: (1.91, 0.81, 0.83, 1.29505),
    3: (2.94, 0.18, 1.17, 0.952474),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.003676, -0.0006314, -9.493e-05),
    4: (0.0, 0.003232, -4.399e-05, -2.333e-06),
    11: (0.0, -0.04587, -0.01552, -0.002335),
    16: (0.0, 0.0248, -0.008002, -0.07749),
}  # fmt: skip


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (5.517, 0.139, 1.78472),  # 1
        (2.921, 0.107, None),
        (2.36, 0.731, 1.60311),
        (-8.165, d4, None),
        (-57.596, 0.086, 1.7495),  # 5
        (0.833, 0.27, None),
        (-1.439, 0.086, 1.53172),
        (1.073, 0.247, 1.80518),
        (-7.825, d9, None),
        (INF, 0.1, None),  # 10
        (1.655, 0.301, 1.51633),
        (-28.491, d12, None),
        (2.09, 0.086, 1.84666),
        (1.047, 0.016, None),
        (1.106, 0.462, 1.60311),  # 15
        (-2.45, 0.537, None),
        (INF, 0.645, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-16")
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
