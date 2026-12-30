"""Zoom lens, 13 elements, 29 to 82.2 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d25
    1: (41.82, 1.477, 35.849895),
    2: (11.321, 5.397, 51.539246),
    3: (0.733, 9.077, 66.270356),
}


def rows(d10, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (143.815, 4.41, 1.60311),  # 1
        (-11075.152, 0.15, None),
        (72.431, 1.93, 1.804),
        (21.799, 8.86, None),
        (280.713, 4.54, 1.63636),  # 5
        (-60.457, 1.01, None),
        (-54.113, 1.41, 1.816),
        (91.691, 1.2, None),
        (36.069, 2.91, 1.80518),
        (66.749, d10, None),  # 10
        (40.052, 3.8, 1.7725),
        (341.176, 2.15, None),
        (26.915, 3.61, 1.713),
        (79.675, 0.13, None),
        (24.767, 3.23, 1.60311),  # 15
        (51.513, 1.41, None),
        (780.489, 2.54, 1.84666),
        (16.954, 3.0, None),
        (79.773, 3.29, 1.7495),
        (-44.533, d20, None),  # 20
        (-148.919, 1.9, 1.60342),
        (-37.656, 1.48, 1.79952),
        (57.978, 2.25, None),
        (63.772, 2.56, 1.6398),
        (-116.395, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4684223A/example-7")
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
