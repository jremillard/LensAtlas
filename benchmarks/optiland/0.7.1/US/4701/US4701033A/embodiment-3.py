"""Zoom lens, 11 elements, 39 to 62 mm, f/3.6 to 4.4. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d15, d20
    1: (2.5, 7.004, 11.196, 4.901326),
    2: (8.669, 4.945, 5.655, 12.50394),
    3: (15.408, 3.0, 1.0, 19.106355),
}


def rows(d4, d7, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (25.284, 1.5, 1.84666),  # 1
        (18.667, 1.5, None),
        (18.911, 7.5, 1.6968),
        (51.664, d4, None),
        (-44.048, 1.3, 1.7725),  # 5
        (23.246, 2.0, 1.75),
        (78.478, d7, None),
        (33.071, 1.916, 1.7725),
        (-48.94, 0.5, None),
        (18.415, 2.1, 1.713),  # 10
        (153.058, 0.5, None),
        (-57.13, 1.788, 1.80518),
        (18.633, 2.156, None),
        (190.658, 3.115, 1.67339),
        (-29.187, d15, None),  # 15
        (-61.755, 3.0, 1.54072),
        (-26.133, 2.5, 1.7725),
        (-60.541, 2.5, None),
        (-24.613, 2.5, 1.7725),
        (-69.265, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4701033A/embodiment-3")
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
