"""Zoom lens, 12 elements, 14.36 to 40.82 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d10, d27
    1: (1.54, 14.78, 5.404571),
    2: (10.21, 9.64, 5.403642),
    3: (15.34, 0.98, 5.407358),
}


def rows(d5, d10, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (109.05, 2.0, 1.80518),  # 1
        (36.607, 7.95, 1.58913),
        (-96.757, 0.12, None),
        (27.396, 4.95, 1.58913),
        (116.339, d5, None),  # 5
        (5301.223, 0.95, 1.62299),
        (11.157, 3.71, None),
        (-18.029, 0.95, 1.51633),
        (15.033, 2.55, 1.80518),
        (82.686, d10, None),  # 10
        (33.586, 2.3, 1.58913),
        (-75.922, 4.43, None),
        (INF, 7.5, 1.51633),
        (INF, 2.5, None),
        (INF, 1.0, None),  # 15
        (17.676, 3.57, 1.7725),
        (148.995, 1.25, None),
        (-24.104, 4.05, 1.84666),
        (31.936, 4.54, None),
        (94.976, 4.33, 1.53172),  # 20
        (-19.343, 1.06, None),
        (23.092, 3.58, 1.7725),
        (-43.434, 2.92, None),
        (-20.912, 0.92, 1.80518),
        (-91.507, 5.0, None),  # 25
        (INF, 6.0, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4712883A/example-1")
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
