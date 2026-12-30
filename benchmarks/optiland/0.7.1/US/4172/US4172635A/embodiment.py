"""Zoom lens, 14 elements, 28.85 to 97 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d25
    1: (0.63, 36.906, 48.71718),
    2: (0.63, 13.811, 70.52369),
    3: (32.397, 4.383, 70.52349),
}


def rows(d5, d12, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (166.67, 1.7, 1.8052),  # 1
        (60.98, 8.2, 1.7495),
        (526.0, 0.1, None),
        (73.56, 4.7, 1.7495),
        (284.8, d5, None),  # 5
        (176.63, 1.5, 1.7495),
        (20.88, 8.3, None),
        (282.3, 3.94, 1.8052),
        (-55.56, 1.2, 1.7495),
        (55.58, 11.5, None),  # 10
        (27.23, 2.2, 1.8052),
        (30.16, d12, None),
        (29.9, 4.0, 1.5176),
        (-177.28, 0.1, None),
        (34.25, 4.0, 1.5176),  # 15
        (186.87, 0.1, None),
        (33.48, 4.5, 1.5176),
        (-40.0, 1.0, 1.7495),
        (50.61, 3.5, None),
        (-185.16, 2.0, 1.8052),  # 20
        (25.31, 2.0, None),
        (-1719.0, 3.0, 1.5176),
        (-30.41, 0.1, None),
        (57.53, 3.0, 1.5176),
        (-224.0, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4172635A/embodiment")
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
out["f_a"] = focal_length(build(table[0:5]))
out["f_b"] = focal_length(build(table[5:12]))
out["f_c"] = focal_length(build(table[12:25]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
