"""Zoom lens, 11 elements, 12 to 72 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d16, d21, d25
    1: (1.0, 34.647, 25.673, 3.797, 6.741896),
    2: (20.518, 15.129, 22.821, 6.65, 6.74143),
    3: (34.647, 1.0, 26.471, 3.0, 6.742),
}


def rows(d6, d11, d16, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (194.2138, 1.5, 1.80518),  # 1
        (59.5678, 0.1, None),
        (61.2093, 7.3, 1.60311),
        (-184.1545, 0.15, None),
        (44.0378, 5.1, 1.6968),  # 5
        (151.5499, d6, None),
        (74.2547, 1.0, 1.7725),
        (17.1596, 6.9, None),
        (-22.7122, 1.0, 1.6779),
        (26.8421, 3.9, 1.84666),  # 10
        (-196.2969, d11, None),
        (88.2234, 3.8, 1.7725),
        (-48.8973, 1.3, None),
        (-27.5304, 1.2, 1.84666),
        (-42.9386, 1.5, None),  # 15
        (INF, d16, None),
        (454.7542, 3.7, 1.6968),
        (-42.3595, 0.15, None),
        (31.6599, 6.6, 1.6968),
        (-31.5807, 1.2, 1.84666),  # 20
        (401.9241, d21, None),
        (INF, 14.0, 1.51633),
        (INF, 1.0, None),
        (INF, 6.0, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-11")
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
