"""Zoom lens, 22 elements, 9 to 126 mm, f/1.9 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d17, d20, d41
    1: (0.9, 47.5, 3.3, 8.268304),
    2: (29.87, 13.91, 7.92, 8.269366),
    3: (47.33, 3.56, 0.81, 8.28967),
}


def rows(d10, d17, d20, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (-268.28, 2.5, 1.76859),  # 1
        (155.18, 3.25, None),
        (218.67, 9.08, 1.43496),
        (-245.12, 13.18, None),
        (273.95, 9.66, 1.49845),  # 5
        (-152.54, 0.15, None),
        (110.93, 8.65, 1.49845),
        (-470.97, 0.15, None),
        (50.11, 6.22, 1.69979),
        (83.23, d10, None),  # 10
        (52.49, 1.0, 1.88814),
        (16.08, 4.89, None),
        (-184.06, 0.8, 1.80811),
        (312.48, 3.84, None),
        (-19.58, 0.8, 1.77621),  # 15
        (24.9, 4.63, 1.85501),
        (-52.52, d17, None),
        (-25.33, 0.9, 1.77621),
        (78.18, 2.71, 1.81265),
        (-135.54, d20, None),  # 20
        (INF, 2.99, None),
        (192.33, 5.85, 1.72794),
        (-29.38, 0.1, None),
        (62.9, 7.03, 1.48915),
        (-25.31, 1.4, 1.88814),  # 25
        (-133.09, 0.1, None),
        (54.58, 7.19, 1.51678),
        (-27.97, 1.5, 1.82017),
        (109.75, 20.13, None),
        (432.94, 6.58, 1.5343),  # 30
        (-35.06, 0.15, None),
        (-225.5, 1.5, 1.83932),
        (32.91, 5.88, 1.48915),
        (-180.72, 0.15, None),
        (93.34, 6.22, 1.48915),  # 35
        (-34.43, 1.4, 1.83932),
        (-66.84, 0.15, None),
        (60.13, 4.88, 1.48915),
        (-100.76, 3.4, None),
        (INF, 55.5, 1.51825),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760967A/example-6")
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
