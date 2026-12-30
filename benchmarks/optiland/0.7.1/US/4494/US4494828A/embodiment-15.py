"""Zoom lens, 15 elements, 35.9 to 145.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d20, d28
    1: (0.8, 20.356, 11.3, 54.3062),
    2: (15.714, 10.888, 5.854, 69.21966),
    3: (28.905, 1.0, 2.552, 82.40892),
}


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (148.29, 2.0, 1.80518),  # 1
        (51.813, 8.5, 1.618),
        (-1263.168, 0.15, None),
        (55.317, 5.3, 1.7725),
        (282.255, d5, None),  # 5
        (128.508, 1.2, 1.7725),
        (18.068, 5.2, None),
        (-98.383, 3.0, 1.75),
        (-24.39, 1.1, 1.7545),
        (69.544, 0.1, None),  # 10
        (30.92, 2.2, 1.80518),
        (108.083, 2.6, None),
        (-29.144, 1.1, 1.62135),
        (-92.923, d14, None),
        (97.931, 3.0, 1.5168),  # 15
        (-59.862, 0.142, None),
        (60.33, 4.0, 1.5168),
        (-40.504, 1.0, None),
        (-33.013, 1.017, 1.80518),
        (-171.775, d20, None),  # 20
        (32.419, 6.084, 1.60323),
        (-59.807, 6.981, None),
        (-40.131, 2.703, 1.834),
        (32.306, 1.933, None),
        (-236.076, 3.052, 1.5168),  # 25
        (-31.095, 0.142, None),
        (49.978, 3.5, 1.5168),
        (-96.905, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4494828A/embodiment-15")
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
