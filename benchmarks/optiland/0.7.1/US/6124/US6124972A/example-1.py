"""Zoom lens, 16 elements, 76.51 to 292 mm, f/4 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d23, d28
    1: (4.0, 36.01, 3.0, 30.24, 16.09, 39.976091),
    2: (28.11, 21.37, 17.63, 16.59, 12.99, 56.732536),
    3: (59.0, 2.49, 36.52, 15.51, 2.99, 67.842087),
}


def rows(d5, d10, d16, d18, d23, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (103.34, 2.8, 1.80518),  # 1
        (65.53, 6.6, 1.51633),
        (1941.34, 0.2, None),
        (212.98, 4.2, 1.48749),
        (-305.81, d5, None),  # 5
        (-115.87, 1.5, 1.7725),
        (131.18, 2.8, None),
        (-57.65, 1.5, 1.60311),
        (60.38, 3.4, 1.84666),
        (313.25, d10, None),  # 10
        (366.28, 3.4, 1.48749),
        (-89.07, 0.2, None),
        (50.08, 5.2, 1.60311),
        (-90.47, 1.5, 1.834),
        (-5450.6, 2.0, None),  # 15
        (INF, d16, None),
        (-85.14, 2.5, 1.51633),
        (-114.6, d18, None),
        (124.6, 4.4, 1.60311),
        (-38.67, 1.5, 1.80518),  # 20
        (-181.93, 0.2, None),
        (56.62, 3.4, 1.51633),
        (-206.31, d23, None),
        (-51.93, 1.5, 1.7725),
        (71.28, 1.4, None),  # 25
        (641.53, 4.0, 1.80518),
        (-38.69, 1.5, 1.6968),
        (-907.33, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124972A/example-1")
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
