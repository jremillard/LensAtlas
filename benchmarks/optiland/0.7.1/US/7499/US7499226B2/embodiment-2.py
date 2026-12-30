"""Magnifying endoscope objective, 9 elements, 1.733 to 1.842 mm, f/7.16 to 7.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.087  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (18.0, 0.16, 2.25),
    2: (3.38, 0.79, 1.61),
    3: (1.8, 1.34, 1.07),
}


def rows(d10, d14):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.36, 1.883),  # 1
        (1.246, 0.73, None),
        (INF, 0.62, 1.514),
        (INF, 0.5, 1.52287),
        (INF, 0.57, None),  # 5
        (31.448, 0.88, 1.48749),
        (-2.017, 0.05, None),
        (3.576, 1.2, 1.48749),
        (-1.879, 0.24, 1.84666),
        (-3.339, d10, None),  # 10
        (INF, 0.02, None),
        (INF, 0.28, 1.48749),
        (1.678, 0.52, 1.84666),
        (1.703, d14, None),
        (19.018, 1.29, 1.48749),  # 15
        (-2.749, 0.02, None),
        (2.793, 1.22, 1.60311),
        (-9.649, 0.42, 1.92286),
        (4.696, 0.87, None),
        (INF, 1.6, 1.51633),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7499226B2/embodiment-2")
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
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
