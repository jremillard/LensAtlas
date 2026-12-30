"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d23, d27
    1: (1.0, 35.388, 23.161, 3.307, 6.789244),
    2: (20.896, 15.492, 20.053, 6.415, 6.789543),
    3: (35.388, 1.0, 23.468, 3.0, 6.789469),
}


def rows(d6, d11, d18, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (239.9118, 1.5, 1.80518),  # 1
        (59.3936, 0.1, None),
        (60.8202, 7.2, 1.60311),
        (-142.9706, 0.15, None),
        (41.774, 4.5, 1.72),  # 5
        (109.6368, d6, None),
        (51.6613, 1.0, 1.834),
        (16.584, 6.9, None),
        (-21.2063, 1.0, 1.6779),
        (25.547, 3.9, 1.84666),  # 10
        (-148.7898, d11, None),
        (134.93, 2.9, 1.80518),
        (-78.1776, 1.0, None),
        (INF, 3.0, None),
        (51.7843, 3.3, 1.7725),  # 15
        (-156.2525, 1.3, None),
        (-44.4456, 1.2, 1.84666),
        (115.7071, d18, None),
        (294.2054, 4.1, 1.7725),
        (-41.9683, 0.15, None),  # 20
        (33.0844, 7.6, 1.6968),
        (-30.5175, 1.2, 1.84666),
        (425.6829, d23, None),
        (INF, 14.0, 1.51633),
        (INF, 1.0, None),  # 25
        (INF, 6.0, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-6")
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
