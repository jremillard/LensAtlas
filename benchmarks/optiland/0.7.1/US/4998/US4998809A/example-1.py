"""Zoom lens, 14 elements, 8.28 to 76.29 mm, f/1.4 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (1.19, 35.46, 3.44, 5.510139),
    2: (34.54, 3.65, 1.89, 5.51806),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (104.07, 2.6, 1.80518),  # 1
        (45.63, 9.3, 1.60311),
        (-163.62, 0.15, None),
        (40.88, 5.0, 1.62299),
        (121.42, d5, None),  # 5
        (163.97, 1.2, 1.834),
        (14.67, 4.54, None),
        (-18.14, 1.0, 1.71299),
        (17.54, 3.5, 1.84666),
        (-93.94, d10, None),  # 10
        (-24.06, 1.0, 1.6968),
        (-134.02, d12, None),
        (105.88, 3.9, 1.71299),
        (-27.07, 1.3, None),
        (INF, 2.0, None),  # 15
        (38.07, 3.2, 1.62299),
        (-156.99, 1.85, None),
        (-24.96, 1.2, 1.84666),
        (-74.34, 0.15, None),
        (22.98, 4.0, 1.62299),  # 20
        (944.98, 10.98, None),
        (23.3, 1.0, 1.80518),
        (11.75, 1.88, None),
        (871.81, 2.5, 1.51633),
        (-46.29, 0.15, None),  # 25
        (15.91, 3.6, 1.62299),
        (INF, 5.0, None),
        (INF, 6.0, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4998809A/example-1")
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
