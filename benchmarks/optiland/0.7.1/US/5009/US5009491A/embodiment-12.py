"""Zoom lens, 10 elements, 9.75 to 28 mm, f/1.2 to 1.94. Optiland 0.7.1.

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
    1: (34.217, 1.5, 0.1209128),
    2: (16.917, 7.795, 0.120279),
    3: (2.0, 23.382, 0.118526),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-89.918, 1.3, 1.72),  # 1
        (15.305, 3.1, 1.80518),
        (31.294, d3, None),
        (-145.653, 1.0, 1.8051),
        (25.525, 3.9, 1.713),  # 5
        (-38.862, 0.1, None),
        (28.611, 3.0, 1.713),
        (-105.893, d8, None),
        (INF, 1.5, None),
        (11.37, 4.0, 1.805),  # 10
        (15.111, 3.0, None),
        (-65.853, 1.7, 1.7569),
        (9.269, 2.6, None),
        (-84.682, 1.9, 1.713),
        (-16.704, 0.1, None),  # 15
        (21.092, 2.4, 1.713),
        (-29.224, 2.0, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-12")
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
