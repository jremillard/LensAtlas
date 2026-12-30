"""Zoom lens, 10 elements, 39 to 62 mm, f/3.5 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d16, d18
    1: (2.0, 6.807, 12.776, 11.504674),
    2: (16.192, 2.84, 3.028, 25.218981),
}


def rows(d5, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (65.765, 1.5, 1.84666),  # 1
        (32.919, 3.3, 1.6968),
        (81.801, 0.15, None),
        (21.854, 3.7, 1.6968),
        (41.983, d5, None),  # 5
        (-56.377, 1.1, 1.6968),
        (23.449, 1.7, 1.84666),
        (61.159, d8, None),
        (-739.579, 2.137, 1.7725),
        (-44.632, 0.15, None),  # 10
        (20.429, 1.75, 1.7725),
        (-168.967, 0.55, None),
        (-25.806, 0.8, 1.75),
        (25.777, 3.176, None),
        (413.929, 2.94, 1.8075),  # 15
        (-21.059, d16, None),
        (-28.941, 1.8, 1.7725),
        (806.731, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4701033A/embodiment-6")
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
print(json.dumps(out))
