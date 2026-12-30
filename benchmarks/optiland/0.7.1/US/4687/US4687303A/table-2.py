"""Zoom lens, 14 elements, 1 to 5.7 mm, f/1.2 to 1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d27
    1: (0.1413, 1.4503, 0.9106, 0.374, 0.8454839),
    2: (1.3573, 1.1726, 0.5219, 0.7627, 0.8447186),
    3: (2.5734, 0.296, 0.1332, 1.1514, 0.8399773),
}


def rows(d5, d10, d11, d16, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (8.8, 0.24, 1.80518),  # 1
        (3.75, 0.77, 1.60311),
        (-10.73, 0.02, None),
        (2.89, 0.35, 1.60311),
        (5.13, d5, None),  # 5
        (4.76, 0.12, 1.7725),
        (1.37, 0.43, None),
        (-1.7, 0.12, 1.7725),
        (1.68, 0.38, 1.84666),
        (80.91, d10, None),  # 10
        (INF, d11, None),
        (21.3, 0.38, 1.7725),
        (-3.91, 0.02, None),
        (4.08, 0.54, 1.744),
        (-2.26, 0.12, 1.84666),  # 15
        (-7.56, d16, None),
        (-1.75, 0.12, 1.7725),
        (-5.72, 0.56, None),
        (INF, 0.41, 1.72),
        (-2.28, 0.01, None),  # 20
        (-14.28, 0.38, 1.72),
        (-3.68, 0.01, None),
        (3.29, 0.41, 1.51633),
        (-1.69, 0.12, 1.84666),
        (-13.75, 0.24, None),  # 25
        (INF, 0.65, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4687303A/table-2")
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
