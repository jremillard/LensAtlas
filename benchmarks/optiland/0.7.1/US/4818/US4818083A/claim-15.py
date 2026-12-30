"""Zoom lens, 11 elements, 12 to 72 mm, f/1.2 to 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d24
    1: (1.0, 40.808, 22.376, 4.181, 6.33261),
    2: (23.87, 17.938, 20.186, 6.371, 6.332414),
    3: (40.808, 1.0, 23.556, 3.0, 6.332521),
}


def rows(d5, d10, d15, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (164.7468, 1.5, 1.80518),  # 1
        (65.8749, 9.9, 1.60311),
        (-184.0637, 0.15, None),
        (48.6323, 5.2, 1.6968),
        (101.2168, d5, None),  # 5
        (57.6084, 1.0, 1.7725),
        (18.9625, 7.3, None),
        (-24.963, 1.0, 1.6779),
        (28.185, 4.0, 1.84666),
        (-260.2746, d10, None),  # 10
        (1399.3348, 4.2, 1.7725),
        (-29.801, 1.1, None),
        (-22.4006, 1.2, 1.84666),
        (-39.0155, 1.5, None),
        (INF, d15, None),  # 15
        (355.6424, 3.8, 1.7725),
        (-43.8189, 0.15, None),
        (41.1951, 6.8, 1.6968),
        (-29.4069, 1.2, 1.84666),
        (-238.5031, d20, None),  # 20
        (INF, 14.0, 1.51633),
        (INF, 1.0, None),
        (INF, 6.0, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/claim-15")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
