"""Zoom lens, 14 elements, 1 to 5.95 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d13, d30
    1: (0.145, 2.877, 0.296, 0.066717),
    2: (2.013, 0.74, 0.564, 0.068599),
    3: (2.812, 0.256, 0.249, 0.071926),
}


def rows(d6, d11, d13, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (6.818, 0.74, 1.6968),  # 1
        (-10.748, 0.13, None),
        (-9.585, 0.26, 1.84666),
        (70.157, 0.01, None),
        (4.587, 0.52, 1.60311),  # 5
        (30.982, d6, None),
        (5.469, 0.1, 1.7725),
        (1.455, 0.43, None),
        (-1.686, 0.09, 1.6968),
        (2.542, 0.27, 1.84666),  # 10
        (-23.551, d11, None),
        (-2.373, 0.09, 1.6968),
        (-33.501, d13, None),
        (INF, 0.09, None),
        (9.23, 0.44, 1.63854),  # 15
        (-1.961, 0.09, None),
        (2.774, 0.35, 1.60311),
        (-7.043, 0.18, None),
        (-2.216, 0.11, 1.7552),
        (16.712, 0.01, None),  # 20
        (1.872, 0.43, 1.60311),
        (-46.772, 1.47, None),
        (-29.353, 0.13, 1.51633),
        (-3.739, 0.01, None),
        (1.791, 0.24, 1.60311),  # 25
        (14.077, 0.17, None),
        (-1.175, 0.09, 1.80518),
        (-2.544, 0.17, None),
        (INF, 0.52, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653874A/example-1")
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
