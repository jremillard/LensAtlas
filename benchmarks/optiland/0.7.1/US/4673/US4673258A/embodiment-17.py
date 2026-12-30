"""Zoom lens, 9 elements, 51.5 to 97.5 mm, f/4.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16, d18
    1: (3.5, 12.744, 13.699, 36.774763),
    2: (14.2, 7.42, 9.532, 46.265288),
    3: (28.5, 2.5, 1.5, 59.217148),
}


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (54.334, 1.2, 1.80518),  # 1
        (36.634, 1.0, None),
        (35.196, 4.3, 1.618),
        (1061.153, d4, None),
        (-46.055, 1.0, 1.618),  # 5
        (-271.248, 1.2, None),
        (-36.145, 1.0, 1.5168),
        (27.752, 0.2, None),
        (26.857, 1.8, 1.80518),
        (47.237, d10, None),  # 10
        (442.691, 2.5, 1.67),
        (-43.827, 0.1, None),
        (40.728, 5.0, 1.62135),
        (-26.438, 1.0, None),
        (-23.808, 1.2, 1.80518),  # 15
        (-56.837, d16, None),
        (40.541, 2.0, 1.4952),
        (23.188, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-17")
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
