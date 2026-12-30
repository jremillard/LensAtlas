"""Zoom lens, 7 elements, 38.8 to 100.9 mm, f/3.8 to 8.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (13.551, 24.124, 10.71),
    2: (9.34, 22.44, 19.444),
    3: (0.5, 20.94, 51.878),
}


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-44.3183, 1.3, 1.77618),  # 1
        (28.1969, 1.0015, None),
        (27.202, 3.2, 1.81264),
        (80.9608, d4, None),
        (41.5626, 3.3, 1.51976),  # 5
        (-38.2214, 0.2, None),
        (17.4343, 4.1, 1.48912),
        (-31.0274, 3.4604, 1.81264),
        (296.1301, d9, None),
        (-10.6703, 1.2, 1.7762),  # 10
        (-25.183, 0.2, None),
        (-243.6491, 4.4, 1.81264),
        (-41.1776, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4936661A/table-ix")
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
