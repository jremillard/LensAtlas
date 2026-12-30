"""Zoom lens, 13 elements, 100 to 283 mm, f/4. Optiland 0.7.1.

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
    1: (145.36, 4.27, 126.2411),
    2: (38.63, 26.62, 169.670948),
    3: (2.1, 47.26, 209.730338),
}


def rows(d10, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (480.45, 15.54, 1.60311),  # 1
        (-21581.57, 0.52, None),
        (253.22, 6.66, 1.804),
        (74.93, 30.55, None),
        (1103.65, 16.09, 1.63636),  # 5
        (-208.16, 2.71, None),
        (-187.17, 4.86, 1.816),
        (321.93, 4.22, None),
        (124.26, 10.65, 1.80518),
        (231.35, d10, None),  # 10
        (142.52, 11.91, 1.7725),
        (1221.67, 7.66, None),
        (95.82, 13.61, 1.713),
        (283.63, 0.45, None),
        (87.86, 11.14, 1.60311),  # 15
        (184.29, 5.0, None),
        (4053.4, 10.03, 1.84666),
        (59.61, 10.0, None),
        (272.84, 11.23, 1.7495),
        (-158.61, d20, None),  # 20
        (-352.02, 10.31, 1.60342),
        (-178.75, 6.24, 1.79952),
        (230.96, 4.28, None),
        (269.81, 8.64, 1.6398),
        (-295.4, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4509833A/example-4")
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
