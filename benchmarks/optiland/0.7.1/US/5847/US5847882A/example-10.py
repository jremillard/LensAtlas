"""Zoom lens, 14 elements, 1 to 19.87 mm, f/1.65 to 3.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d28
    1: (0.22, 6.68, 0.58, 2.45, 1.046483),
    2: (5.2, 1.7, 2.08, 0.95, 1.038084),
    3: (6.61, 0.29, 0.61, 2.42, 1.039721),
}


def rows(d6, d12, d18, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (16.732, 0.29, 1.846659),  # 1
        (7.953, 0.05, None),
        (8.799, 0.86, 1.603112),
        (-32.308, 0.04, None),
        (5.653, 0.76, 1.603112),  # 5
        (19.248, d6, None),
        (9.166, 0.15, 1.882997),
        (1.503, 0.53, None),
        (-2.044, 0.15, 1.804),
        (5.523, 0.21, None),  # 10
        (5.616, 0.44, 1.846659),
        (-5.616, d12, None),
        (INF, 0.32, None),
        (73.706, 0.61, 1.719995),
        (-4.809, 0.05, None),  # 15
        (5.495, 1.23, 1.719995),
        (-2.423, 0.17, 1.846659),
        (-8.359, d18, None),
        (-3.083, 0.49, 1.846659),
        (-1.899, 0.17, 1.603112),  # 20
        (3.989, d21, None),
        (9.068, 0.69, 1.51633),
        (-3.667, 0.05, None),
        (3.03, 0.15, 1.846659),
        (1.459, 1.13, 1.517417),  # 25
        (-12.233, 0.49, None),
        (INF, 0.91, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5847882A/example-10")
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
