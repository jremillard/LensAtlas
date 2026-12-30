"""Zoom lens, 13 elements, 36 to 97 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d19, d23
    1: (0.8, 20.35, 10.761, 34.47294),
    2: (6.88, 9.796, 9.061, 46.72492),
    3: (14.837, 2.0, 7.961, 55.61954),
}


def rows(d5, d14, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (111.111, 1.7, 1.80518),  # 1
        (44.444, 7.5, 1.6968),
        (302.938, 0.1, None),
        (43.716, 4.7, 1.6968),
        (179.572, d5, None),  # 5
        (116.172, 2.5, 1.80518),
        (-181.818, 1.3, 1.744),
        (16.378, 6.0, None),
        (-210.939, 1.0, 1.6968),
        (38.27, 0.1, None),  # 10
        (24.705, 3.8, 1.80518),
        (168.276, 2.0, None),
        (-34.0, 1.0, 1.6968),
        (-140.06, d14, None),
        (1453.91, 2.5, 1.62135),  # 15
        (-35.438, 0.1, None),
        (17.778, 6.5, 1.51602),
        (-23.168, 2.0, 1.80741),
        (57.326, d19, None),
        (2753.303, 4.0, 1.7106),  # 20
        (-23.278, 5.8, None),
        (-14.394, 1.5, 1.8075),
        (-25.06, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4494828A/embodiment-6")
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
