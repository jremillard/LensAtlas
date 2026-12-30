"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.043  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d12
    1: (14.245, 0.7123, 0.2279, -0.00637),
    2: (1.5385, 0.1673, 0.7729, -0.006366),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (2.6667, 0.1994, 1.51633),  # 1
        (0.3493, 0.4274, None),
        (INF, 0.1083, None),
        (-1.0188, 0.4387, 1.51633),
        (-0.6439, d5, None),  # 5
        (2.9248, 1.1453, 1.51633),
        (-2.0177, 0.1766, None),
        (1.4803, 1.2137, 1.51633),
        (-1.0849, 0.7123, 1.84666),
        (5.3578, d10, None),  # 10
        (3.6279, 0.4217, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4764001A/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
