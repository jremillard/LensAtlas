"""Zoom lens, 8 elements, 25 to 12.3 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.61  # no value depends on it

POSITIONS = {  # d3, d6, d17
    1: (14.635, 3.0, 9.411816),
    2: (8.649, 13.476, 9.411557),
    3: (1.5, 19.631, 9.411496),
}


def rows(d3, d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (39.064, 1.2, 1.80518),  # 1
        (23.03, 4.1, 1.691),
        (-199.877, d3, None),
        (-51.773, 1.0, 1.6935),
        (8.957, 3.2, 1.80518),  # 5
        (16.871, d6, None),
        (INF, 1.5, None),
        (14.1, 3.1, 1.713),
        (-42.404, 2.624, None),
        (-13.251, 4.931, 1.7552),  # 10
        (17.883, 1.611, None),
        (65.1, 4.466, 1.67),
        (-14.473, 0.1, None),
        (18.071, 4.001, 1.67),
        (-112.445, 2.0, None),  # 15
        (INF, 3.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
