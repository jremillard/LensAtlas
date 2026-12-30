"""Zoom lens, 10 elements, 9.75 to 28 mm, f/1.12 to 1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (34.816, 1.5, 0.1310573),
    2: (17.194, 7.831, 0.1312032),
    3: (2.0, 23.509, 0.1310197),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-86.659, 1.3, 1.744),  # 1
        (14.6, 3.6, 1.80518),
        (34.882, d3, None),
        (123.53, 1.1, 1.80518),
        (20.555, 4.3, 1.713),  # 5
        (-70.507, 0.1, None),
        (32.315, 3.1, 1.713),
        (-92.03, d8, None),
        (INF, 1.5, None),
        (11.268, 2.7, 1.805),  # 10
        (14.977, 4.4, None),
        (-45.979, 1.5, 1.7569),
        (10.256, 2.6, None),
        (-155.484, 2.0, 1.713),
        (-16.577, 0.1, None),  # 15
        (19.597, 2.5, 1.713),
        (-31.607, 2.0, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-14")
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
