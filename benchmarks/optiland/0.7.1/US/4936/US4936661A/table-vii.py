"""Zoom lens, 8 elements, 15.4 to 34.99 mm, f/3 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1
EPD = 0.77  # no value depends on it

POSITIONS = {  # d7, d13, d15
    1: (6.38, 0.39, 1.365703),
    2: (3.09, 8.78, 1.404666),
    3: (0.16, 25.83, 1.431957),
}


def rows(d7, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-6.158, 0.76, 1.7479),  # 1
        (11.182, 3.2, 1.643),
        (-9.424, 0.01, None),
        (-124.66, 1.6, 1.7162),
        (-14.943, 0.01, None),  # 5
        (22.372, 2.2, 1.5498),
        (-21.169, d7, None),
        (-31.047, 1.8, 1.4891),
        (-13.987, 0.13, None),
        (-40.796, 0.57, 1.8083),  # 10
        (65.847, 5.75, None),
        (-9.6, 0.4, 1.8108),
        (-23.928, d13, None),
        (25.924, 2.28, 1.5187),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4936661A/table-vii")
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
