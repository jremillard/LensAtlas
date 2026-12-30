"""Zoom lens, 13 elements, 1 to 5.7 mm, f/1.85 to 1.93. Optiland 0.7.1.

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
    1: (0.19, 2.4, 0.25, 0.816959),
    2: (1.74, 0.55, 0.56, 0.812644),
    3: (2.34, 0.36, 0.14, 0.818819),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (8.316, 0.173, 1.80518),  # 1
        (3.747, 0.847, 1.51633),
        (-8.737, 0.027, None),
        (2.965, 0.472, 1.58913),
        (9.946, d5, None),  # 5
        (38.512, 0.125, 1.7725),
        (1.388, 0.327, None),
        (-1.845, 0.111, 1.6968),
        (1.846, 0.319, 1.84666),
        (INF, d10, None),  # 10
        (-2.723, 0.111, 1.71299),
        (-21.652, d12, None),
        (6.36, 0.277, 1.70154),
        (-3.347, 0.208, None),
        (INF, 0.347, None),  # 15
        (4.488, 0.333, 1.744),
        (-4.488, 0.116, None),
        (-1.773, 0.111, 1.80518),
        (251.515, 0.069, None),
        (4.438, 0.333, 1.7725),  # 20
        (-3.399, 0.887, None),
        (2.675, 0.111, 1.80518),
        (1.339, 0.065, None),
        (2.158, 0.333, 1.65844),
        (-3.632, 0.555, None),  # 25
        (INF, 0.833, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5056900A/example-7")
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
