"""Tele zoom with fixed rear part, 103 to 195.3 mm, F/4.5, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d19
    1: (1.84, 15.22, 50.263916),
    2: (32.89, 8.17, 50.28267),
    3: (46.59, 2.28, 50.278527),
}


def rows(d4, d9, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (90.61, 2.2, 1.80518),  # 1
        (53.77, 1.3, None),
        (56.01, 7.5, 1.61765),
        (-297.06, d4, None),
        (-3005.24, 1.6, 1.56873),  # 5
        (58.38, 3.37, None),
        (-53.26, 1.6, 1.6968),
        (35.1, 3.7, 1.84666),
        (114.59, d9, None),
        (143.85, 4.7, 1.60311),  # 10
        (-67.73, 0.15, None),
        (54.42, 6.7, 1.56883),
        (-47.86, 1.8, 1.84666),
        (-292.17, 11.5, None),
        (INF, 42.98, None),  # 15
        (108.23, 3.8, 1.57135),
        (-113.02, 14.15, None),
        (-36.31, 2.5, 1.60311),
        (-216.81, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4478496A/example-2")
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
