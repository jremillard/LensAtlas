"""Zoom lens, 7 elements, 40 to 60 mm, f/4.5 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (26.42, 5.006985),
    2: (19.01, 19.510011),
    3: (14.07, 34.013144),
}


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (22.86, 1.54, 1.7725),  # 1
        (60.85, 1.3, None),
        (-17.48, 2.44, 1.79952),
        (47.49, 0.4, None),
        (201.94, 3.51, 1.7725),  # 5
        (-23.9, 0.15, None),
        (265.24, 1.0, 1.6727),
        (36.32, 3.4, 1.60311),
        (-20.66, d9, None),
        (-23.17, 1.0, 1.6516),  # 10
        (249.48, 1.05, None),
        (-148.32, 4.5, 1.717),
        (-57.4, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659186A/example-2")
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
