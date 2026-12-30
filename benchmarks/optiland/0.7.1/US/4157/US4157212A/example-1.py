"""Zoom lens, 9 elements, 28.8 to 44 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (19.829, 37.18298),
    2: (10.707, 41.99104),
    3: (2.04, 48.97034),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (73.187, 3.6, 1.58913),  # 1
        (339.741, 0.1, None),
        (90.633, 1.6, 1.8061),
        (19.167, 7.46, None),
        (-400.0, 1.6, 1.64),  # 5
        (49.487, 3.26, None),
        (34.0, 3.0, 1.80518),
        (94.65, d8, None),
        (81.015, 3.0, 1.7725),
        (-66.82, 2.03, None),  # 10
        (21.5, 7.0, 1.65844),
        (94.396, 1.99, None),
        (-62.9, 4.28, 1.84666),
        (21.928, 3.59, None),
        (-350.0, 2.6, 1.58267),  # 15
        (-31.044, 0.1, None),
        (-250.0, 3.16, 1.51633),
        (-28.889, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4157212A/example-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:8]))
out["f_b"] = focal_length(build(table[8:18]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
