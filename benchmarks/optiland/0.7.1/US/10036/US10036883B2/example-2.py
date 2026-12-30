"""Endoscope zoom objective, 8 elements, 0.99 to 1.28 mm, f/7 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.049  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (14.9, 0.83, 0.261),
    2: (2.56, 0.28, 0.811),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.348, 1.883),  # 1
        (1.119, 0.657, None),
        (INF, 0.348, 1.72916),
        (0.804, 0.278, 1.84666),
        (9.45, d5, None),  # 5
        (INF, 0.075, None),
        (1.433, 0.435, 1.883),
        (4.916, 0.212, None),
        (INF, 0.261, 1.92286),
        (0.854, 0.565, 1.816),  # 10
        (-1.519, d11, None),
        (-0.871, 0.261, 1.816),
        (-1.875, 0.044, None),
        (INF, 0.443, 1.84666),
        (-2.22, 0.97, None),  # 15
        (INF, 0.87, 1.51407),
        (INF, 0.227, 1.51),
        (INF, 0.027, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10036883B2/example-2")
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
