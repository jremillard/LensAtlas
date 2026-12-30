"""Zoom lens, 11 elements, 1 to 2.53 mm, f/2.5 to 2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21, d23
    1: (0.11, 1.96, 0.59, 0.18, 0.733705),
    2: (0.76, 1.3, 0.44, 0.33, 0.733394),
    3: (1.47, 0.6, 0.29, 0.48, 0.733339),
}


def rows(d5, d10, d13, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (12.838, 0.25, 1.846659),  # 1
        (4.823, 0.67, 1.62041),
        (-23.308, 0.04, None),
        (2.924, 0.5, 1.772499),
        (7.275, d5, None),  # 5
        (5.758, 0.14, 1.834807),
        (1.055, 0.61, None),
        (-1.852, 0.13, 1.772499),
        (2.183, 0.4, 1.846659),
        (-4.664, d10, None),  # 10
        (INF, 0.36, None),
        (5.225, 0.22, 1.639999),
        (-5.73, d13, None),
        (1.504, 0.43, 1.772499),
        (-12.639, 0.09, None),  # 15
        (-4.382, 0.36, 1.805181),
        (1.305, 0.14, None),
        (10.118, 0.36, 1.696797),
        (-2.767, 0.04, None),
        (2.257, 0.32, 1.563839),  # 20
        (-36.635, d21, None),
        (INF, 0.9, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104547A/example-3")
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
