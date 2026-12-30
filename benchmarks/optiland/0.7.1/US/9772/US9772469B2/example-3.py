"""Telephoto lens, 7 elements, 75 mm, f/2.85. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d7
    1: (INF, 5.5396),
    2: (549.88, 10.56583),
    3: (299.83, 15.59206),
}


def rows(d7):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (37.839, 3.82, 1.618),  # 1
        (272.474, 11.49, None),
        (27.476, 5.44, 1.497),
        (-70.667, 3.09, 1.60342),
        (18.755, 0.88, None),  # 5
        (26.305, 3.06, 1.788),
        (77.619, d7, None),
        (INF, 2.0, None),
        (-56.871, 6.95, 1.84666),
        (-18.512, 2.13, 1.62004),  # 10
        (17.14, 10.5, None),
        (26.847, 3.41, 1.6779),
        (-414.636, 20.19, None),
        (INF, 0.75, 1.51633),
        (INF, 1.0, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9772469B2/example-3")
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
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
