"""Zoom lens, 15 elements, 12 to 72 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.6  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (1.236, 23.637, 7.423, 17.581497),
    2: (16.49, 6.735, 9.071, 17.581184),
    3: (25.895, 5.216, 1.185, 17.580894),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (88.07, 2.0, 1.80518),  # 1
        (41.84, 9.9, 1.58913),
        (-258.048, 0.2, None),
        (36.332, 7.7, 1.58913),
        (159.61, d5, None),  # 5
        (201.972, 0.95, 1.755),
        (16.024, 4.3, None),
        (-29.861, 0.8, 1.6968),
        (19.232, 3.3, 1.80518),
        (351.175, d10, None),  # 10
        (-19.742, 0.9, 1.5168),
        (-164.566, d12, None),
        (-128.696, 3.1, 1.6968),
        (-27.758, 0.1, None),
        (88.423, 2.7, 1.58913),  # 15
        (-205.483, 3.71, None),
        (21.235, 4.6, 1.5168),
        (-53253.093, 0.3, None),
        (46.946, 2.2, 1.5168),
        (122.227, 1.6, None),  # 20
        (-51.893, 1.05, 1.80518),
        (385.111, 11.1, None),
        (211.881, 1.1, 1.80518),
        (19.52, 3.3, None),
        (44.027, 2.8, 1.6968),  # 25
        (-28.418, 0.12, None),
        (16.457, 2.4, 1.6968),
        (29.254, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4699474A/embodiment-4")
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
