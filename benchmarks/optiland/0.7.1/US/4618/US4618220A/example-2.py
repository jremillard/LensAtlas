"""Zoom lens, 12 elements, 103 to 197 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (1.63, 16.56, 4.0, 43.15234),
    2: (25.14, 8.58, 1.52, 43.185074),
    3: (37.26, 0.72, 4.0, 43.195783),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (75.54, 2.2, 1.80518),  # 1
        (48.97, 7.0, 1.53996),
        (-384.66, 0.15, None),
        (157.01, 3.0, 1.51633),
        (315.56, d5, None),  # 5
        (-360.24, 1.6, 1.71285),
        (44.79, 4.13, None),
        (-42.08, 1.6, 1.7432),
        (39.05, 5.0, 1.80518),
        (-131.66, d10, None),  # 10
        (168.47, 6.8, 1.62374),
        (-30.21, 1.5, 1.80518),
        (-54.76, d13, None),
        (INF, 1.5, None),
        (53.59, 8.0, 1.6393),  # 15
        (-81.31, 1.9, 1.84666),
        (904.24, 70.65, None),
        (-25.9, 1.78, 1.6935),
        (-38.22, 0.15, None),
        (61.74, 3.6, 1.6727),  # 20
        (82.98, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4618220A/example-2")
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
