"""Zoom lens, 11 elements, 77.85 to 193.77 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20
    1: (2.373, 14.0, 62.869841),
    2: (37.119, 6.255, 62.871116),
    3: (46.104, 1.269, 62.875928),
}


def rows(d5, d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (90.87, 2.2, 1.80518),  # 1
        (50.31, 6.68, 1.61484),
        (330.67, 0.12, None),
        (114.15, 3.01, 1.60311),
        (-685.53, d5, None),  # 5
        (-275.46, 1.45, 1.804),
        (47.55, 3.14, None),
        (-40.1, 1.45, 1.804),
        (26.48, 3.79, 1.84666),
        (1790.39, d10, None),  # 10
        (266.51, 2.66, 1.6935),
        (-60.96, 0.15, None),
        (47.49, 4.63, 1.67003),
        (-38.51, 1.29, 1.84666),
        (-1590.54, 1.3, None),  # 15
        (INF, 34.65, None),
        (108.18, 3.63, 1.58913),
        (-92.22, 13.44, None),
        (-30.24, 3.2, 1.62374),
        (-57.26, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4639095A/example-3")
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
