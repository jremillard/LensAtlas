"""Zoom projection lens, 9 elements, 104.27 to 166.84 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17, d19
    1: (49.9, 0.0, 198.0, 14.94417),
    2: (27.31, 35.01, 198.0, 14.92737),
    3: (7.55, 86.02, 198.0, 13.19869),
}


def rows(d6, d16, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (154.87, 3.6, 1.51633),  # 1
        (55.33, 10.2, None),
        (-1307.57, 3.2, 1.51633),
        (65.22, 18.68, None),
        (75.12, 6.22, 1.74077),  # 5
        (121.27, d6, None),
        (136.24, 7.7, 1.66672),
        (-169.24, 30.1, None),
        (-61.44, 2.8, 1.72825),
        (-194.22, 14.19, None),  # 10
        (-139.81, 3.1, 1.64769),
        (286.17, 2.03, None),
        (-983.59, 9.47, 1.51633),
        (-62.8, 0.2, None),
        (302.61, 8.71, 1.51633),  # 15
        (-108.03, d16, None),
        (INF, d17, None),
        (140.0, 12.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5550679A/example-2")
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
