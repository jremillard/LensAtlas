"""Zoom lens, 14 elements, 1 to 5.95 mm, f/1.45. Optiland 0.7.1.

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
    1: (0.112, 3.008, 0.391, 0.040084),
    2: (2.066, 0.771, 0.674, 0.040685),
    3: (2.9, 0.263, 0.348, 0.042474),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (11.064, 0.23, 1.80518),  # 1
        (4.384, 0.888, 1.51633),
        (-10.574, 0.008, None),
        (3.836, 0.532, 1.62299),
        (16.727, d5, None),  # 5
        (15.333, 0.106, 1.7725),
        (1.61, 0.39, None),
        (-2.076, 0.097, 1.6968),
        (1.933, 0.293, 1.84666),
        (-116.818, d10, None),  # 10
        (-2.371, 0.097, 1.6968),
        (-21.393, d12, None),
        (14.181, 0.408, 1.6968),
        (-2.342, 0.097, None),
        (3.211, 0.328, 1.60311),  # 15
        (-11.824, 0.17, None),
        (-2.411, 0.113, 1.80518),
        (-5.26, 0.012, None),
        (1.776, 0.488, 1.60311),
        (-41.262, 0.876, None),  # 20
        (-23.017, 0.071, 1.80518),
        (0.986, 0.484, None),
        (10.254, 0.177, 1.51633),
        (-2.493, 0.012, None),
        (1.32, 0.417, 1.51633),  # 25
        (-5.847, 0.674, None),
        (INF, 0.532, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4525036A/example-2")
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
