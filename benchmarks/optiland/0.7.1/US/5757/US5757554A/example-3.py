"""Zoom lens, 28 elements, 6.7 to 99.83 mm, f/1.64 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 35
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d10, d13, d20, d27, d34, d51
    1: (2.88, 7.23, 6.02, 0.72, 110.03, 2.05, 6.421346),
    2: (2.88, 7.23, 6.02, 28.72, 76.03, 8.05, 6.421225),
    3: (2.88, 7.23, 6.02, 48.72, 47.76, 16.32, 6.422119),
    4: (2.88, 7.23, 6.02, 60.72, 26.38, 25.7, 6.421249),
    5: (2.88, 7.23, 6.02, 70.38, 2.17, 40.25, 6.417602),
}


def rows(d6, d10, d13, d20, d27, d34, d51):
    """Surfaces 1 to 51: radius, thickness, index."""
    return [
        (428.42, 3.5, 1.69979),  # 1
        (70.23, 35.61, None),
        (-176.61, 3.0, 1.77621),
        (288.24, 0.15, None),
        (160.33, 12.23, 1.81265),  # 5
        (-12815.11, d6, None),
        (1180.86, 11.08, 1.67279),
        (-209.7, 0.2, None),
        (3253.46, 9.57, 1.67279),
        (-205.01, d10, None),  # 10
        (-404.06, 2.5, 1.77621),
        (97.57, 12.64, 1.49845),
        (-955.04, d13, None),
        (192.78, 2.5, 1.93306),
        (122.52, 12.96, 1.49845),  # 15
        (-188.01, 0.2, None),
        (154.01, 11.71, 1.43496),
        (-192.02, 0.2, None),
        (61.83, 5.23, 1.49845),
        (86.99, d20, None),  # 20
        (64.71, 1.65, 1.77621),
        (34.74, 7.41, None),
        (-62.94, 1.51, 1.77621),
        (61.81, 7.77, None),
        (-43.75, 1.51, 1.77621),  # 25
        (206.59, 4.75, 1.93306),
        (-72.54, d27, None),
        (-535.12, 6.13, 1.48915),
        (-50.92, 0.21, None),
        (263.61, 8.55, 1.64254),  # 30
        (-47.42, 1.65, 1.81265),
        (-147.42, 0.21, None),
        (53.95, 7.03, 1.48915),
        (-646.25, d34, None),
        (INF, 4.1, None),  # 35
        (-34.54, 0.96, 1.65425),
        (24.78, 3.36, 1.70443),
        (49.32, 6.58, None),
        (-29.97, 1.03, 1.64254),
        (-2416.74, 6.0, 1.69417),  # 40
        (-27.45, 23.38, None),
        (106.21, 8.48, 1.48915),
        (-30.74, 1.51, 1.76168),
        (-39.63, 0.14, None),
        (197.65, 1.31, 1.76168),  # 45
        (27.77, 6.72, 1.51678),
        (-220.14, 0.76, None),
        (44.21, 3.99, 1.48915),
        (INF, 5.7, None),
        (INF, 47.57, 1.51825),  # 50
        (INF, d51, None),  # 51
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757554A/example-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
