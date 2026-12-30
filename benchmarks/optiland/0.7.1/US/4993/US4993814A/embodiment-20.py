"""Zoom lens, 5 elements, 14.2 to 23.4 mm, f/3.5 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.71  # no value depends on it

POSITIONS = {  # d2, d8, d11
    1: (13.87, 1.0, 10.05196),
    2: (8.646, 2.545, 10.05192),
    3: (1.4, 6.076, 10.05232),
}


def rows(d2, d8, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 1.5, 1.58913),  # 1
        (16.832, d2, None),
        (10.265, 2.7, 1.8075),
        (-35.205, 2.0, None),
        (-8.666, 1.7, 1.80518),  # 5
        (10.138, 1.1, None),
        (26.379, 2.6, 1.7545),
        (-8.268, d8, None),
        (INF, 2.0, None),
        (INF, 8.0, 1.5168),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-20")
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
