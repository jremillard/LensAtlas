"""Zoom lens, 12 elements, 1 to 5.57 mm, f/1.8 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d17, d25
    1: (0.13, 1.48, 0.7, 0.829016),
    2: (2.0, 0.63, 0.51, 1.019747),
    3: (3.09, 0.13, 0.96, 0.576274),
}


def rows(d5, d10, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (10.544, 0.15, 1.80518),  # 1
        (3.912, 0.526, 1.51633),
        (-14.433, 0.021, None),
        (3.148, 0.365, 1.71999),
        (9.833, d5, None),  # 5
        (3.985, 0.086, 1.834),
        (0.779, 0.278, None),
        (-0.949, 0.086, 1.51742),
        (1.329, 0.268, 1.84666),
        (-4.089, d10, None),  # 10
        (INF, 0.12, None),
        (4.856, 0.333, 1.6968),
        (-1.71, 0.062, None),
        (-1.368, 0.086, 1.80518),
        (-3.129, 0.016, None),  # 15
        (1.603, 0.204, 1.51633),
        (3.124, d17, None),
        (3.212, 0.086, 1.84666),
        (1.607, 0.078, None),
        (5.453, 0.268, 1.60311),  # 20
        (-2.315, 0.016, None),
        (2.028, 0.258, 1.51633),
        (INF, 0.537, None),
        (INF, 0.645, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5134524A/example-6")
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
