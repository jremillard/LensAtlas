"""Zoom lens, 17 elements, 195 to 77.2 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d12, d28
    1: (42.916, 4.213, 1.459, 51.343221),
    2: (26.28, 14.273, 8.035, 51.343176),
    3: (5.05, 39.536, 4.002, 51.343087),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (95.563, 4.3, 1.51823),  # 1
        (720.269, 0.12, None),
        (105.41, 1.68, 1.7545),
        (45.765, 7.77, 1.61272),
        (1470.976, d5, None),  # 5
        (115.78, 1.2, 1.72),
        (41.103, 5.623, None),
        (-45.187, 1.5, 1.6),
        (42.526, 3.2, 1.78472),
        (220.131, d10, None),  # 10
        (-123.721, 1.5, 1.67),
        (843.056, d12, None),
        (223.538, 2.8, 1.74),
        (-58.573, 0.12, None),
        (62.726, 3.3, 1.51763),  # 15
        (-65.386, 1.95, 1.80518),
        (290.458, 2.8, None),
        (40.612, 5.828, 1.48749),
        (-55.165, 1.523, 1.72342),
        (44.16, 0.351, None),  # 20
        (41.659, 3.99, 1.48749),
        (-111.2, 25.96, None),
        (98.244, 2.5, 1.78472),
        (-1153.801, 1.5, 1.5168),
        (26.452, 22.0, None),  # 25
        (45.668, 4.0, 1.72),
        (2749.518, 1.0, 1.71736),
        (88.147, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4492437A/embodiment-1")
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
