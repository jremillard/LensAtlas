"""Zoom lens, 7 elements, 1 to 5.55 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (0.21, 1.81, 1.31, 1.000962),
    2: (1.95, 0.75, 1.01, 1.297429),
    3: (2.97, 0.13, 1.35, 0.960457),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.003998, -0.0006729, -0.0003751),
    4: (0.0, 0.00439, -0.0006121, -0.0001113),
    6: (0.0, -0.4179, 0.1636, -2.229),
    10: (0.0, -0.03262, -0.002253, -0.004352),
    15: (0.0, 0.02254, -0.01402, -0.0266),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (6.472, 0.139, 1.78472),  # 1
        (3.187, 0.107, None),
        (2.382, 0.731, 1.60311),
        (-7.852, d4, None),
        (-2.548, 0.086, 1.7432),  # 5
        (0.726, 0.313, None),
        (1.69, 0.247, 1.80518),
        (5.147, d8, None),
        (INF, 0.13, None),
        (2.207, 0.301, 1.60311),  # 10
        (-9.711, d11, None),
        (2.283, 0.086, 1.84666),
        (1.121, 0.016, None),
        (1.175, 0.462, 1.60311),
        (-2.394, 0.537, None),  # 15
        (INF, 0.645, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-21")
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
