"""Zoom lens, 10 elements, 36.2 to 130.52 mm, f/3.6 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (24.24, 13.49, 9.933356),
    2: (8.71, 3.97, 42.317021),
    3: (0.99, 0.48, 80.083616),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-77.35, 1.75, 1.804),  # 1
        (27.02, 2.02, None),
        (29.8, 5.04, 1.69895),
        (1478.05, d4, None),
        (39.14, 3.15, 1.51633),  # 5
        (-79.32, 0.2, None),
        (30.57, 5.62, 1.58267),
        (-27.06, 1.6, 1.84666),
        (351.1, 6.42, None),
        (INF, 1.14, None),  # 10
        (72.18, 1.33, 1.834),
        (25.68, 0.7, None),
        (55.31, 2.32, 1.68893),
        (-47.77, d14, None),
        (97.8, 3.21, 1.59551),  # 15
        (-35.21, 0.18, None),
        (218.03, 1.3, 1.834),
        (40.9, 5.41, None),
        (-15.49, 1.5, 1.60311),
        (-104.28, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-17")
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
