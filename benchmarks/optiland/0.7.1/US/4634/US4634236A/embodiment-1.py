"""Zoom lens, 10 elements, 28.7 to 82.9 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d19
    1: (0.95, 25.76, 5.96, 33.661066),
    2: (15.72, 10.53, 11.17, 38.833918),
    3: (32.53, 1.5, 30.26, 30.629633),
}


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (65.298, 1.5, 1.80518),  # 1
        (46.101, 6.5, 1.7425),
        (288.388, d3, None),
        (95.054, 1.0, 1.801),
        (17.014, 7.5, None),  # 5
        (-178.026, 0.8, 1.801),
        (100.496, 1.44, None),
        (28.897, 3.0, 1.80518),
        (59.98, d9, None),
        (25.055, 2.55, 1.7425),  # 10
        (-126.952, 2.0, None),
        (19.625, 2.0, 1.6405),
        (35.451, 1.9, None),
        (-65.234, 4.49, 1.80741),
        (17.383, 2.68, None),  # 15
        (58.444, 3.16, 1.618),
        (-30.237, d17, None),
        (-277.984, 2.0, 1.80518),
        (-116.391, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634236A/embodiment-1")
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
