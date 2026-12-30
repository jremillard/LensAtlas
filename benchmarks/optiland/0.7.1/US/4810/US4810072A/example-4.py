"""Zoom lens, 11 elements, 29 to 67.8 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18, d19, d22
    1: (29.389, 0.202, 1.8, 36.588104),
    2: (9.38, 6.186, 10.1, 36.599208),
    3: (0.821, 12.17, 18.4, 36.617111),
}


def rows(d6, d18, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (52.1, 1.8, 1.79952),  # 1
        (18.5, 7.0, None),
        (11191.64, 1.45, 1.7725),
        (51.76, 2.2, None),
        (30.63, 3.2, 1.80518),  # 5
        (80.73, d6, None),
        (28.04, 3.4, 1.6516),
        (989.54, 1.55, None),
        (INF, 0.45, None),
        (29.67, 2.8, 1.60311),  # 10
        (47.51, 0.12, None),
        (17.76, 2.8, 1.60311),
        (44.09, 1.62, None),
        (-891.52, 1.3, 1.84666),
        (23.0, 1.48, 1.834),  # 15
        (15.0, 2.16, None),
        (70.04, 2.6, 1.72342),
        (-39.48, d18, None),
        (INF, d19, None),
        (-61.96, 1.2, 1.7859),  # 20
        (1065.77, 4.0, 1.54814),
        (-46.61, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810072A/example-4")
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
