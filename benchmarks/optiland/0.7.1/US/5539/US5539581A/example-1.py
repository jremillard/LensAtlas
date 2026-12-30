"""Zoom lens, 8 elements, 36 to 77.6 mm, f/3.9 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15
    1: (31.5162, 46.9186),
    2: (16.066, 57.7923),
    3: (1.9355, 79.2292),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (65.941, 1.6, 1.834),  # 1
        (21.663, 6.0, None),
        (-119.939, 1.5, 1.834),
        (71.36, 2.15, None),
        (40.732, 3.7, 1.80518),  # 5
        (-493.366, d6, None),
        (48.87, 2.0, 1.72),
        (422.928, 0.1, None),
        (20.803, 2.7, 1.51823),
        (72.239, 0.1, None),  # 10
        (19.805, 6.8, 1.5168),
        (-121.457, 1.7, 1.8061),
        (13.733, 6.25, None),
        (101.398, 2.2, 1.58913),
        (-51.511, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539581A/example-1")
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
