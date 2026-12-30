"""Telephoto lens, 14 elements, 490.5 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (233.3, 15.0, 1.496999),  # 1
    (-694.478, 36.06, None),
    (115.681, 14.0, 1.496999),
    (1695.578, 3.6, None),
    (-500.911, 5.0, 1.7865),  # 5
    (173.774, 17.9, None),
    (114.513, 15.5, 1.43387),
    (-399.628, 0.71, None),
    (66.962, 8.0, 1.51633),
    (53.781, 25.0, None),  # 10
    (360.12, 8.0, 1.846659),
    (-129.705, 3.0, 1.850259),
    (119.592, 71.09, None),
    (114.524, 10.0, 1.691002),
    (-60.959, 2.5, 1.846659),  # 15
    (-229.737, 4.0, None),
    (INF, 4.6, None),
    (116.346, 2.0, 1.6779),
    (42.845, 5.18, None),
    (-67.8, 2.86, 1.846658),  # 20
    (-31.608, 2.0, 1.733997),
    (128.914, 6.67, None),
    (124.945, 4.5, 1.48749),
    (-147.029, 5.0, None),
    (98.259, 4.5, 1.518206),  # 25
    (-282.836, 20.0, None),
    (INF, 50.0, None),
    (INF, 2.0, 1.51633),
    (INF, 63.916046, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6115188A/example-13")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
