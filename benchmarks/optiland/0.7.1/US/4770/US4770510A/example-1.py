"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.2 to 1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.124, 2.0903, 0.3156, 0.581187),
    2: (2.064, 0.3422, 0.1235, 0.58155),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (6.729, 0.129, 1.80518),  # 1
        (3.268, 0.688, 1.51633),
        (-14.013, 0.016, None),
        (2.899, 0.494, 1.60311),
        (16.365, d5, None),  # 5
        (7.392, 0.086, 1.6968),
        (1.249, 0.371, None),
        (-1.614, 0.086, 1.6968),
        (1.614, 0.311, 1.84666),
        (14.619, d10, None),  # 10
        (-2.968, 0.086, 1.713),
        (-54.15, d12, None),
        (23.923, 0.473, 1.713),
        (-2.192, 0.107, None),
        (INF, 0.215, None),  # 15
        (3.691, 0.387, 1.65844),
        (-7.849, 0.178, None),
        (-2.464, 0.107, 1.80518),
        (-10.541, 0.016, None),
        (2.981, 0.301, 1.60311),  # 20
        (39.216, 1.374, None),
        (4.951, 0.086, 1.80518),
        (1.792, 0.132, None),
        (5.722, 0.333, 1.51633),
        (-2.313, 0.016, None),  # 25
        (2.092, 0.311, 1.51633),
        (-12.884, 0.43, None),
        (INF, 0.591, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770510A/example-1")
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
