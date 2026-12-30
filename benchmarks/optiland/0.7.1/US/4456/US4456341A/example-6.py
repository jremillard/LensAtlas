"""Zoom lens, 13 elements, 71 to 149.16 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d23
    1: (3.3, 24.92, 11.27, 36.797067),
    2: (22.5, 13.89, 3.09, 36.807603),
    3: (33.62, 0.49, 5.36, 36.813034),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (120.38, 2.4, 1.80518),  # 1
        (64.11, 6.33, 1.60311),
        (-3415.78, 0.15, None),
        (95.36, 3.5, 1.51633),
        (-1433.03, d5, None),  # 5
        (-169.29, 3.3, 1.84666),
        (-45.63, 1.5, 1.51633),
        (47.12, 3.15, None),
        (-41.79, 1.5, 1.6425),
        (215.27, d10, None),  # 10
        (150.99, 5.1, 1.50137),
        (-27.02, 1.5, 1.80518),
        (-43.37, d13, None),
        (30.67, 3.5, 1.49831),
        (69.77, 0.15, None),  # 15
        (36.01, 2.3, 1.49831),
        (101.37, 0.71, None),
        (194.08, 1.6, 1.80518),
        (86.63, 37.85, None),
        (-16.97, 1.6, 1.66672),  # 20
        (-27.9, 0.15, None),
        (64.08, 3.3, 1.59551),
        (834.12, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4456341A/example-6")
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
