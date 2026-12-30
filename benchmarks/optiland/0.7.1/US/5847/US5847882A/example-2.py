"""Zoom lens, 15 elements, 1 to 19.6 mm, f/1.85 to 3.59. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d15, d23, d25, d33
    1: (0.25, 5.53, 1.73, 0.32, 2.73, 1.175465),
    2: (4.27, 1.5, 0.66, 2.85, 1.26, 1.200839),
    3: (5.41, 0.37, 0.36, 2.09, 2.32, 1.196922),
}


def rows(d6, d14, d15, d23, d25, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (12.8, 0.33, 1.846659),  # 1
        (6.548, 0.24, None),
        (8.744, 0.93, 1.603112),
        (-91.307, 0.05, None),
        (5.318, 1.05, 1.603112),  # 5
        (89.506, d6, None),
        (68.327, 0.16, 1.882997),
        (1.718, 0.51, None),
        (-4.669, 0.16, 1.834807),
        (2.903, 0.27, None),  # 10
        (3.294, 0.61, 1.846659),
        (-6.563, 0.02, None),
        (-11.877, 0.16, 1.772499),
        (9.429, d14, None),
        (INF, d15, None),  # 15
        (8.067, 0.8, 1.603112),
        (-5.091, 0.05, None),
        (3.527, 0.82, 1.603112),
        (-12.033, 0.09, None),
        (-6.103, 0.27, 1.834),  # 20
        (2.842, 0.05, None),
        (3.131, 0.72, 1.603112),
        (-5.316, d23, None),
        (-5.373, 0.19, 1.772499),
        (5.527, d25, None),  # 25
        (8.977, 0.82, 1.603112),
        (-4.983, 0.05, None),
        (3.004, 0.19, 1.846659),
        (2.084, 0.1, None),
        (2.367, 0.9, 1.51633),  # 30
        (559.466, 0.55, None),
        (INF, 1.19, 1.51633),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5847882A/example-2")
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
