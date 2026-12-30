"""Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (11.007, 2.8, 1.6, 2.0, 0.650311),
    2: (5.196, 8.611, 1.477, 2.123, 0.649884),
    3: (1.0, 12.807, 1.753, 1.847, 0.649302),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (26.737, 1.3, 1.84666),  # 1
        (17.165, 1.3, None),
        (19.729, 3.95, 1.713),
        (-129.683, d4, None),
        (-57.733, 1.0, 1.713),  # 5
        (9.296, 1.7, None),
        (9.837, 2.4, 1.84666),
        (12.555, d8, None),
        (INF, d9, None),
        (-75.036, 2.1, 1.7725),  # 10
        (-16.68, 0.1, None),
        (8.824, 2.9, 1.7725),
        (-142.727, 0.5, None),
        (-31.305, 3.9, 1.80518),
        (6.935, 1.1, None),  # 15
        (17.8, 2.8, 1.78831),
        (-19.209, d17, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-23")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
