"""Zoom lens, 8 elements, 36 to 67.9 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d6, d17
    1: (6.28, 33.0, 45.22903),
    2: (6.28, 2.2, 68.23684),
}


def rows(d4, d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (40.58, 2.6, 1.6935),  # 1
        (23.33, 6.9, None),
        (412.23, 1.7, 1.66672),
        (34.33, d4, None),
        (34.49, 3.6, 1.7552),  # 5
        (67.31, d6, None),
        (34.69, 4.1, 1.62299),
        (-191.85, 0.1, None),
        (28.69, 3.3, 1.60311),
        (63.67, 1.7, None),  # 10
        (INF, 1.2, None),
        (26.48, 3.1, 1.56384),
        (43.06, 1.5, None),
        (-116.37, 2.3, 1.80518),
        (19.6, 5.6, None),  # 15
        (107.49, 2.9, 1.62004),
        (-34.11, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4781446A/numerical-example-3")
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
print(json.dumps(out))
