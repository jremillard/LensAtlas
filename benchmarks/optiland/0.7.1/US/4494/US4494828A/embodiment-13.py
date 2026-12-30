"""Zoom lens, 17 elements, 36 to 195 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15, d21, d31
    1: (0.827, 35.955, 17.5, 62.59112),
    2: (23.56, 16.185, 3.5, 82.58979),
    3: (31.665, 2.0, 1.0, 100.5874),
}


def rows(d6, d15, d21, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (145.226, 2.0, 1.84666),  # 1
        (53.379, 0.5, None),
        (53.273, 11.0, 1.691),
        (-1485.309, 0.1, None),
        (63.508, 5.7, 1.801),  # 5
        (252.056, d6, None),
        (106.967, 1.2, 1.7545),
        (20.059, 6.6, None),
        (-120.952, 0.8, 1.618),
        (65.839, 0.15, None),  # 10
        (30.303, 3.391, 1.84666),
        (95.566, 4.075, None),
        (-36.325, 0.8, 1.691),
        (48.78, 2.5, 1.75),
        (486.779, d15, None),  # 15
        (330.832, 2.9, 1.5168),
        (-52.585, 0.1, None),
        (49.472, 3.787, 1.53241),
        (-71.892, 1.0, None),
        (-55.226, 1.0, 1.80518),  # 20
        (789.764, d21, None),
        (30.05, 3.5, 1.58267),
        (250.393, 5.035, None),
        (-630.529, 3.5, 1.801),
        (30.609, 3.694, None),  # 25
        (-129.507, 2.4, 1.51823),
        (-40.228, 0.1, None),
        (52.91, 1.0, 1.85),
        (39.961, 5.7, 1.4952),
        (-38.158, 1.0, 1.58144),  # 30
        (-84.115, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4494828A/embodiment-13")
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
