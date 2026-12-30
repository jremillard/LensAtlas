"""Zoom lens, 10 elements, 77.89 to 193.59 mm, f/4.5. Optiland 0.7.1.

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
    1: (1.57, 14.8, 50.070792),
    2: (44.63, 7.74, 50.070738),
    3: (59.83, 1.55, 50.054294),
}


def rows(d3, d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (88.52, 2.6, 1.80518),  # 1
        (44.81, 9.3, 1.6393),
        (-326.99, d3, None),
        (-194.94, 1.45, 1.7725),
        (60.82, 2.35, None),  # 5
        (-53.91, 2.5, 1.7725),
        (27.4, 4.1, 1.84666),
        (187.07, d8, None),
        (209.26, 2.6, 1.6935),
        (-65.14, 0.15, None),  # 10
        (46.86, 4.8, 1.67003),
        (-37.24, 1.5, 1.84666),
        (1223.59, 2.5, None),
        (INF, 35.2, None),
        (127.06, 3.5, 1.58913),  # 15
        (-82.62, 17.5, None),
        (-29.18, 4.3, 1.6228),
        (-63.65, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4650291A/example-1")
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
