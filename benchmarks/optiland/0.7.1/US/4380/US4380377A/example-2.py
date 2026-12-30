"""Zoom lens, 13 elements, 70.08 to 204.45 mm, f/4. Optiland 0.7.1.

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
    1: (0.59, 34.13, 18.83, 42.46384),
    2: (32.92, 17.63, 3.01, 42.447372),
    3: (44.24, 0.77, 8.55, 42.438078),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (174.085, 3.0, 1.80518),  # 1
        (74.284, 6.33, 1.61272),
        (-600.585, 0.2, None),
        (92.882, 4.63, 1.61272),
        (1834.33, d5, None),  # 5
        (674.462, 1.5, 1.713),
        (41.276, 4.2, None),
        (-48.238, 1.5, 1.713),
        (37.326, 3.9, 1.80518),
        (6553.094, d10, None),  # 10
        (102.552, 5.07, 1.51633),
        (-34.933, 1.5, 1.7552),
        (-60.262, d13, None),
        (34.997, 4.0, 1.51633),
        (122.331, 0.2, None),  # 15
        (43.163, 3.0, 1.51633),
        (92.608, 7.25, None),
        (-838.758, 1.5, 1.80518),
        (109.555, 38.64, None),
        (-18.256, 1.5, 1.7725),  # 20
        (-28.964, 0.15, None),
        (77.498, 3.0, 1.5927),
        (-310.218, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4380377A/example-2")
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
