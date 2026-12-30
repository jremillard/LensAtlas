"""Zoom lens, 18 elements, 1 to 9.87 mm, f/1.6 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d33
    1: (0.095, 1.248, 0.122, 2.269, 1.913506),
    2: (2.436, 0.844, 1.83, 0.401, 1.960569),
    3: (3.683, 0.095, 1.975, 0.1, 1.928467),
}


def rows(d5, d10, d15, d20, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (21.1, 0.2, 1.80518),  # 1
        (6.81, 1.1, 1.60311),
        (-19.23, 0.01, None),
        (5.0, 0.65, 1.6968),
        (11.28, d5, None),  # 5
        (12.04, 0.1, 1.7725),
        (2.1, 0.77, None),
        (-3.35, 0.1, 1.7725),
        (2.2, 0.45, 1.84666),
        (92.81, d10, None),  # 10
        (7.16, 0.4, 1.7725),
        (-5.79, 0.01, None),
        (3.27, 0.7, 1.7725),
        (-2.51, 0.1, 1.84666),
        (27.37, d15, None),  # 15
        (4.33, 0.1, 1.834),
        (1.5, 0.28, None),
        (-1.43, 0.1, 1.7725),
        (4.66, 0.3, 1.84666),
        (-3.81, d20, None),  # 20
        (INF, 0.1, None),
        (12.33, 0.3, 1.6968),
        (-7.33, 0.01, None),
        (3.49, 0.3, 1.6968),
        (12.4, 0.01, None),  # 25
        (1.58, 0.3, 1.6968),
        (4.12, 0.25, None),
        (13.88, 0.1, 1.80518),
        (1.36, 0.2, None),
        (2.95, 0.4, 1.51633),  # 30
        (-8.04, 0.01, None),
        (2.81, 0.4, 1.51633),
        (-9.59, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4749266A/example-2")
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
