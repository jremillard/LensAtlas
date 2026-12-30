"""Zoom lens, 9 elements, 51.5 to 97.5 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16, d18
    1: (3.0, 9.5, 15.391, 36.499765),
    2: (12.5, 5.8, 11.334, 44.256443),
    3: (24.456, 2.5, 1.5, 57.388321),
}


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (38.893, 1.2, 1.84666),  # 1
        (28.511, 1.0, None),
        (28.685, 4.5, 1.618),
        (-5566.066, d4, None),
        (-29.247, 1.0, 1.6968),  # 5
        (57.395, 0.8, None),
        (-99.732, 1.022, 1.6968),
        (38.949, 0.2, None),
        (33.188, 2.2, 1.80518),
        (165.045, d10, None),  # 10
        (-544.093, 2.5, 1.60311),
        (-30.05, 0.1, None),
        (44.169, 4.0, 1.6228),
        (-20.784, 0.5, None),
        (-19.569, 1.0, 1.80518),  # 15
        (-42.077, d16, None),
        (76.197, 2.0, 1.4952),
        (27.219, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-15")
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
