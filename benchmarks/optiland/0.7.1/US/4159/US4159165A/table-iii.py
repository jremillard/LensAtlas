"""Zoom lens, 10 elements, 24.5 to 47 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19
    1: (26.678, 40.27896),
    2: (0.5, 60.33037),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (138.914, 4.311, 1.723),  # 1
        (-4499.984, 0.2, None),
        (81.344, 3.494, 1.743),
        (19.449, 9.955, None),
        (243.411, 2.5, 1.62),  # 5
        (28.774, 4.278, None),
        (28.163, 4.0, 1.757),
        (59.412, d8, None),
        (70.251, 4.0, 1.582),
        (405.396, 1.0, None),  # 10
        (48.48, 2.5, 1.757),
        (15.07, 3.4, 1.584),
        (-385.591, 1.7, None),
        (19.361, 3.5, 1.593),
        (194.059, 1.814, None),  # 15
        (872.546, 6.633, 1.785),
        (19.239, 2.922, None),
        (132.125, 2.193, 1.804),
        (-36.867, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4159165A/table-iii")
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
