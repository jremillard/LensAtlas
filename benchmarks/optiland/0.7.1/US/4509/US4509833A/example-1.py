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
    1: (145.27, 4.04, 126.919992),
    2: (38.93, 26.25, 170.00983),
    3: (2.23, 46.91, 210.094076),
}


def rows(d10, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (479.18, 15.36, 1.60311),  # 1
        (-21237.43, 0.52, None),
        (252.81, 6.64, 1.804),
        (74.75, 30.46, None),
        (1101.35, 16.04, 1.63636),  # 5
        (-207.87, 2.7, None),
        (-186.83, 4.85, 1.816),
        (321.36, 4.17, None),
        (123.97, 10.54, 1.80518),
        (231.17, d10, None),  # 10
        (142.08, 11.83, 1.7725),
        (1212.17, 7.64, None),
        (95.57, 13.59, 1.713),
        (282.55, 0.45, None),
        (87.69, 11.11, 1.60311),  # 15
        (183.77, 4.98, None),
        (3926.24, 9.99, 1.84666),
        (59.48, 9.96, None),
        (272.38, 11.18, 1.7495),
        (-158.35, d20, None),  # 20
        (-323.0, 10.2, 1.60342),
        (-180.6, 6.23, 1.79952),
        (230.61, 3.52, None),
        (269.25, 8.94, 1.6398),
        (-277.18, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4509833A/example-1")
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
