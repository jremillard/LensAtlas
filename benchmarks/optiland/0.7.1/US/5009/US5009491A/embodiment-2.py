"""Zoom lens, 10 elements, 11.2 to 32.3 mm, f/1.62 to 2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.56  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (30.459, 1.0, 2.480702),
    2: (18.713, 6.931, 2.480755),
    3: (2.8, 30.105, 2.480618),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-72.337, 1.3, 1.691),  # 1
        (15.385, 2.7, 1.80518),
        (32.644, d3, None),
        (-234.791, 2.5, 1.691),
        (-26.387, 0.1, None),  # 5
        (20.859, 4.1, 1.691),
        (-32.359, 1.2, 1.80518),
        (46.371, d8, None),
        (INF, 1.3, None),
        (8.315, 2.5, 1.805),  # 10
        (14.197, 0.8, None),
        (2907.23, 2.1, 1.7545),
        (7.559, 2.1, None),
        (-25.475, 1.8, 1.6935),
        (-12.031, 0.1, None),  # 15
        (21.195, 2.0, 1.6935),
        (-86.5, 2.0, None),
        (INF, 8.0, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-2")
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
