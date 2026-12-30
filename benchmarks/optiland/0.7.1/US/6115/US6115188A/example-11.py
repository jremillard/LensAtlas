"""Telephoto lens, 14 elements, 490.43 mm, f/4.1. Optiland 0.7.1.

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
    (191.078, 16.0, 1.496999),  # 1
    (-837.511, 60.0, None),
    (148.397, 11.0, 1.496999),
    (-2763.679, 2.89, None),
    (-359.504, 5.0, 1.834807),  # 5
    (221.369, 0.3, None),
    (111.847, 13.5, 1.43387),
    (-521.704, 0.3, None),
    (60.0, 8.0, 1.51633),
    (50.66, 26.25, None),  # 10
    (21073.76, 4.5, 1.846659),
    (-289.113, 3.0, 1.804),
    (134.845, 94.24, None),
    (INF, 3.0, None),
    (123.705, 2.0, 1.805177),  # 15
    (48.507, 7.5, 1.622992),
    (-225.974, 1.5, None),
    (96.072, 4.5, 1.846659),
    (-179.965, 2.0, 1.622992),
    (44.217, 5.19, None),  # 20
    (-109.53, 2.0, 1.806098),
    (103.109, 3.0, None),
    (195.226, 4.0, 1.622992),
    (-295.92, 0.2, None),
    (75.744, 4.0, 1.772499),  # 25
    (341.622, 30.0, None),
    (INF, 20.0, None),
    (INF, 2.0, 1.51633),
    (INF, 77.287344, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6115188A/example-11")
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
