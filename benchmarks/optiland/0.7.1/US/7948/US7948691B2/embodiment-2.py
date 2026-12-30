"""Telephoto lens, 15 elements, 390.09 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (270.27, 14.5, 1.48749),  # 1
    (-835.232, 31.14, None),
    (138.907, 20.35, 1.43387),
    (-523.327, 0.19, None),
    (-499.366, 4.3, 1.72047),  # 5
    (310.896, 27.04, None),
    (96.687, 14.92, 1.43387),
    (664.543, 0.24, None),
    (63.598, 6.0, 1.51633),
    (51.493, 24.99, None),  # 10
    (461.177, 5.35, 1.80809),
    (-178.181, 3.2, 1.834),
    (117.578, 73.69, None),
    (INF, 10.03, None),
    (285.718, 7.19, 1.72916),  # 15
    (-69.727, 2.18, 1.84666),
    (-247.741, 0.84, None),
    (81.104, 5.31, 1.84666),
    (-151.144, 2.0, 1.6968),
    (41.763, 5.33, None),  # 20
    (-163.217, 1.7, 1.883),
    (95.192, 2.18, None),
    (93.284, 5.74, 1.834),
    (-356.898, 8.32, None),
    (63.599, 9.04, 1.7495),  # 25
    (-95.263, 1.87, 1.80809),
    (101.811, 11.05, None),
    (INF, 2.2, 1.48749),
    (INF, 66.749306, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7948691B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
