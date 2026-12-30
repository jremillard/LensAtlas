"""Zoom lens, 14 elements, 1 to 5.956 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (0.094, 3.006, 0.426, 0.028101),
    2: (2.047, 0.768, 0.71, 0.028377),
    3: (2.882, 0.26, 0.384, 0.028933),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (9.041, 0.235, 1.80518),  # 1
        (4.214, 0.883, 1.51633),
        (-14.61, 0.013, None),
        (4.0, 0.541, 1.60311),
        (25.089, d5, None),  # 5
        (18.52, 0.106, 1.7725),
        (1.623, 0.387, None),
        (-2.015, 0.097, 1.6968),
        (2.015, 0.284, 1.84666),
        (-37.466, d10, None),  # 10
        (-2.345, 0.097, 1.6968),
        (-19.477, d12, None),
        (12.026, 0.417, 1.6968),
        (-2.363, 0.097, None),
        (2.452, 0.417, 1.56384),  # 15
        (-7.619, 0.146, None),
        (-2.626, 0.113, 1.84666),
        (-19.095, 0.013, None),
        (1.511, 0.532, 1.60311),
        (-36.047, 0.829, None),  # 20
        (-2.711, 0.071, 1.834),
        (0.949, 0.245, None),
        (3.31, 0.248, 1.51633),
        (-2.109, 0.013, None),
        (1.221, 0.47, 1.51633),  # 25
        (-4.062, 0.532, None),
        (INF, 0.532, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4525036A/example-1")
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
