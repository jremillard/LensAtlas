"""Zoom lens, 8 elements, 8.15 to 23.5 mm, f/2.8 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (14.12, 8.85, -0.01977137),
    2: (6.69, 13.87, -0.02584655),
    3: (2.5, 22.03, -0.03750998),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (11.573, 0.8, 1.83481),  # 1
        (5.811, 1.81, None),
        (-76.111, 0.8, 1.83481),
        (14.73, 0.79, None),
        (10.242, 1.45, 1.80518),  # 5
        (32.51, d6, None),
        (12.02, 1.45, 1.62299),
        (32.842, 0.2, None),
        (11.33, 1.44, 1.651),
        (26.752, 0.1, None),  # 10
        (6.993, 2.58, 1.65844),
        (-13.637, 0.8, 1.71736),
        (4.38, 0.41, None),
        (8.94, 1.48, 1.6727),
        (72.84, d15, None),  # 15
        (INF, 5.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155629A/example-5")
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
