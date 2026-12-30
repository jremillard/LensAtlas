"""Zoom lens, 12 elements, 70 to 136 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d24
    1: (65.46, 2.04, 79.61306),
    2: (25.65, 2.04, 100.0404),
    3: (1.06, 2.04, 124.5561),
}


def rows(d8, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (189.551, 8.0, 1.72916),  # 1
        (-919.436, 0.2, None),
        (1170.419, 3.0, 1.834),
        (45.376, 13.29, None),
        (-213.975, 2.8, 1.60311),  # 5
        (246.255, 4.95, None),
        (82.92, 6.5, 1.80518),
        (476.18, d8, None),
        (80.606, 6.0, 1.7725),
        (-448.217, 0.2, None),  # 10
        (78.398, 4.3, 1.67),
        (133.508, 0.2, None),
        (58.415, 4.2, 1.6968),
        (107.304, 7.28, None),
        (-193.509, 12.0, 1.80518),  # 15
        (44.121, 6.16, None),
        (246.478, 5.0, 1.67),
        (-65.697, d18, None),
        (5400.802, 4.2, 1.59551),
        (-79.115, 0.2, None),  # 20
        (-89.33, 2.0, 1.816),
        (61.503, 1.2, None),
        (75.508, 4.5, 1.804),
        (-323.125, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4198127A/example-4")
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
