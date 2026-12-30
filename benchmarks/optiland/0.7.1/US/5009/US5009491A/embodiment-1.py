"""Zoom lens, 10 elements, 10.2 to 24.4 mm, f/1.62 to 1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (25.914, 2.0, 0.9395935),
    2: (15.132, 7.473, 0.9398797),
    3: (2.8, 22.453, 0.9397263),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-81.533, 1.3, 1.691),  # 1
        (15.335, 2.9, 1.80518),
        (32.059, d3, None),
        (268.96, 2.7, 1.691),
        (-29.224, 0.1, None),  # 5
        (19.339, 4.3, 1.691),
        (-35.812, 1.2, 1.80518),
        (36.605, d8, None),
        (INF, 1.3, None),
        (8.536, 2.1, 1.805),  # 10
        (16.396, 0.8, None),
        (-87.972, 1.9, 1.7545),
        (7.867, 2.1, None),
        (-23.49, 1.5, 1.6935),
        (-11.883, 0.1, None),  # 15
        (18.4, 2.8, 1.72),
        (-26.163, 1.5, None),
        (INF, 8.0, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-1")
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
