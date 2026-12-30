"""Zoom lens, 13 elements, 1 to 5.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.17, 2.54, 0.14, 0.754189),
    2: (1.75, 0.58, 0.52, 0.751697),
    3: (2.37, 0.28, 0.2, 0.757118),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (9.212, 0.159, 1.80518),  # 1
        (3.732, 0.722, 1.51633),
        (-8.793, 0.027, None),
        (2.935, 0.43, 1.62299),
        (9.844, d5, None),  # 5
        (11.124, 0.111, 1.6968),
        (1.186, 0.339, None),
        (-1.621, 0.111, 1.6968),
        (1.622, 0.305, 1.84666),
        (INF, d10, None),  # 10
        (-2.618, 0.111, 1.6968),
        (-18.819, d12, None),
        (6.635, 0.305, 1.65844),
        (-2.685, 0.458, None),
        (INF, 0.25, None),  # 15
        (2.86, 0.333, 1.71999),
        (-10.778, 0.136, None),
        (-1.95, 0.111, 1.80518),
        (INF, 0.139, None),
        (3.6, 0.347, 1.67003),  # 20
        (-3.6, 0.746, None),
        (1.688, 0.111, 1.80518),
        (1.13, 0.103, None),
        (2.159, 0.319, 1.51633),
        (-3.907, 0.75, None),  # 25
        (INF, 0.639, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5056900A/example-2")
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
