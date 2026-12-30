"""Telephoto lens, 11 elements, 105.187 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d19
    1: (INF, 9.8444, 2.5291, 42.947301),
    2: (268.6618, 16.5398, 28.7699, 42.947647),
}


def rows(d6, d11, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (78.231, 4.15, 1.76684),  # 1
        (663.375, 0.7, None),
        (31.99, 6.7, 1.76684),
        (79.989, 4.0, 1.58267),
        (-177.053, 3.3, 1.7552),  # 5
        (23.92, d6, None),
        (-43.896, 8.0, 1.67003),
        (-58.056, 3.0, None),
        (309.188, 2.0, 1.71736),
        (63.787, 4.0, 1.7335),  # 10
        (-63.636, d11, None),
        (-111.194, 4.0, 1.66755),
        (-53.353, 2.0, None),
        (-113.983, 1.8, 1.80218),
        (45.948, 1.8, None),  # 15
        (41.777, 6.0, 1.66446),
        (-130.887, 4.6, None),
        (-40.915, 2.0, 1.79631),
        (-109.967, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4392724A/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
