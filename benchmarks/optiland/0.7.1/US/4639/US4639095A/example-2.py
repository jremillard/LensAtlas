"""Zoom lens, 10 elements, 77.85 to 192.34 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d18
    1: (1.562, 14.8, 50.011696),
    2: (44.622, 7.74, 50.011766),
    3: (59.598, 1.674, 50.007983),
}


def rows(d3, d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (88.53, 2.6, 1.80518),  # 1
        (44.77, 9.29, 1.6393),
        (-326.47, d3, None),
        (-194.61, 1.45, 1.7725),
        (60.7, 2.39, None),  # 5
        (-53.9, 2.5, 1.7725),
        (27.34, 4.13, 1.84666),
        (188.93, d8, None),
        (208.9, 2.57, 1.6935),
        (-65.14, 0.15, None),  # 10
        (46.92, 4.8, 1.67003),
        (-37.23, 1.53, 1.84666),
        (1209.76, 1.6, None),
        (INF, 36.1, None),
        (127.99, 3.54, 1.58913),  # 15
        (-82.86, 17.61, None),
        (-29.16, 4.3, 1.6228),
        (-62.99, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4639095A/example-2")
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
