"""Zoom lens, 14 elements, 1 to 5.7 mm, f/1.25 to 1.45. Optiland 0.7.1.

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
    1: (0.1736, 2.4778, 0.3333, 0.760076),
    2: (1.847, 0.5955, 0.5423, 0.759002),
    3: (2.5424, 0.295, 0.1474, 0.75633),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (14.245, 0.22, 1.80518),  # 1
        (4.488, 0.88, 1.60311),
        (-11.11, 0.02, None),
        (3.482, 0.49, 1.6968),
        (10.5, d5, None),  # 5
        (9.849, 0.11, 1.7725),
        (1.532, 0.42, None),
        (-1.924, 0.11, 1.735),
        (1.925, 0.35, 1.84666),
        (-34.795, d10, None),  # 10
        (-2.392, 0.11, 1.6968),
        (-30.443, d12, None),
        (9.794, 0.48, 1.713),
        (-2.514, 0.34, None),
        (INF, 0.22, None),  # 15
        (5.844, 0.33, 1.6968),
        (-8.457, 0.24, None),
        (-2.141, 0.13, 1.84666),
        (-4.49, 0.02, None),
        (2.059, 0.43, 1.6968),  # 20
        (10.866, 0.94, None),
        (2.706, 0.11, 1.84666),
        (1.167, 0.33, None),
        (-5.443, 0.28, 1.51633),
        (-2.351, 0.02, None),  # 25
        (1.48, 0.47, 1.62299),
        (-22.532, 0.22, None),
        (INF, 0.58, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4621905A/example-4")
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
