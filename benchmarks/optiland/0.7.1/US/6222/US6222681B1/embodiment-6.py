"""Zoom lens, 9 elements, 4.8 to 13 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (1.487, 9.339, 4.497, 1.009, 5.416852),
    2: (6.919, 3.906, 2.545, 2.961, 5.398686),
    3: (9.618, 1.207, 1.268, 4.238, 5.400353),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (38.817, 0.984, 1.81263),  # 1
        (18.976, 1.837, None),
        (45.334, 3.287, 1.62555),
        (-72.027, 0.2, None),
        (16.246, 2.875, 1.77621),  # 5
        (44.61, d6, None),
        (29.41, 0.709, 1.8393),
        (4.787, 2.332, None),
        (-11.969, 0.714, 1.71615),
        (8.904, 2.48, 1.85505),  # 10
        (-39.023, d11, None),
        (INF, 1.68, None),
        (22.123, 2.117, 1.71615),
        (-20.195, d14, None),
        (11.861, 1.1, 1.85505),  # 15
        (4.902, 3.642, 1.62555),
        (-15.591, d17, None),
        (INF, 4.21, 1.51872),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6222681B1/embodiment-6")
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
