"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22, d26
    1: (1.0, 34.097, 18.71, 4.62, 1.07366),
    2: (20.175, 14.922, 16.296, 7.034, 1.073838),
    3: (34.097, 1.0, 20.33, 3.0, 1.073766),
}


def rows(d5, d10, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (172.1071, 1.5, 1.80518),  # 1
        (58.7963, 10.3, 1.60311),
        (-182.7541, 0.15, None),
        (42.7525, 6.7, 1.6968),
        (116.4808, d5, None),  # 5
        (79.8595, 1.0, 1.834),
        (16.8977, 6.5, None),
        (-21.0692, 1.0, 1.6779),
        (27.9713, 3.8, 1.84666),
        (-85.4768, d10, None),  # 10
        (93.5629, 3.4, 1.834),
        (-58.2455, 0.15, None),
        (42.6717, 2.5, 1.834),
        (263.3215, 2.0, None),
        (-47.098, 1.2, 1.84666),  # 15
        (89.1812, 1.8, None),
        (INF, d17, None),
        (218.8046, 3.8, 1.7725),
        (-37.4666, 0.15, None),
        (28.8015, 6.6, 1.6968),  # 20
        (-27.3008, 1.2, 1.84666),
        (144.0063, d22, None),
        (INF, 14.0, 1.51633),
        (INF, 1.0, None),
        (INF, 6.0, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-9")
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
