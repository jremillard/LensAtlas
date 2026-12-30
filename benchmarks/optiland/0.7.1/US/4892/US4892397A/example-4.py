"""Zoom lens, 14 elements, 1 to 7.6 mm, f/1.4 to 2.2. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d12, d29
    1: (0.13, 2.45, 0.28, 0.942575),
    2: (1.6, 0.58, 0.67, 0.9512),
    3: (2.4, 0.37, 0.08, 0.965867),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (10.92, 0.16, 1.80518),  # 1
        (3.73, 0.66, 1.60311),
        (-9.55, 0.01, None),
        (3.07, 0.4, 1.6968),
        (8.98, d5, None),  # 5
        (18.55, 0.08, 1.7725),
        (1.26, 0.34, None),
        (-1.54, 0.07, 1.6968),
        (1.54, 0.23, 1.84666),
        (-5622.78, d10, None),  # 10
        (-2.58, 0.1, 1.6968),
        (-23.59, d12, None),
        (12.41, 0.46, 1.63854),
        (-2.25, 0.08, None),
        (INF, 0.17, None),  # 15
        (3.94, 0.49, 1.60311),
        (-3.94, 0.15, None),
        (-2.13, 0.13, 1.80518),
        (-31.57, 0.01, None),
        (2.41, 0.52, 1.58267),  # 20
        (-7.1, 1.44, None),
        (31.28, 0.08, 1.834),
        (1.44, 0.14, None),
        (5.83, 0.24, 1.49831),
        (-2.72, 0.01, None),  # 25
        (1.52, 0.34, 1.56384),
        (-12.89, 0.42, None),
        (INF, 0.34, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4892397A/example-4")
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
