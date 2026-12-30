"""Zoom lens, 13 elements, 28.7 to 83 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13, d18, d21
    1: (59.0, 4.0, 9.834, 37.952233),
    2: (21.696, 7.156, 6.678, 49.2688),
    3: (1.0, 12.334, 1.5, 63.290166),
}


def rows(d7, d13, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-707.864, 4.0, 1.5168),  # 1
        (-161.313, 0.15, None),
        (1950.952, 2.5, 1.80741),
        (32.35, 8.6, None),
        (-1704.971, 2.1, 1.6172),  # 5
        (31.516, 7.5, 1.80518),
        (183.409, d7, None),
        (49.814, 2.5, 1.6968),
        (106.016, 1.5, 1.80518),
        (27.316, 6.5, 1.6935),  # 10
        (-72.798, 0.15, None),
        (27.605, 4.0, 1.67),
        (77.232, d13, None),
        (-240.154, 3.0, 1.80518),
        (-39.239, 1.3, 1.67),  # 15
        (60.219, 1.709, None),
        (-122.343, 1.2, 1.6968),
        (86.952, d18, None),
        (80.41, 1.2, 1.834),
        (15.056, 5.0, 1.6),  # 20
        (-52.9, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4516839A/example-2")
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
