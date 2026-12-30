"""Magnifying endoscope objective, 10 elements, 1.787 to 2.336 mm, f/5.87 to 7.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.089  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (20.0, 0.15, 2.57),
    2: (2.0, 1.47, 1.26),
    3: (0.88, 2.53, 0.2),
}


def rows(d10, d14):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.36, 1.883),  # 1
        (1.318, 0.73, None),
        (INF, 0.62, 1.514),
        (INF, 0.47, None),
        (7.097, 1.69, 1.48749),  # 5
        (-1.911, 0.24, 1.84666),
        (-2.14, 0.02, None),
        (4.116, 0.82, 1.64),
        (-2.181, 0.12, 2.0033),
        (-5.343, d10, None),  # 10
        (INF, 0.02, None),
        (-5.181, 0.19, 1.603),
        (1.143, 0.24, 1.68893),
        (2.182, d14, None),
        (6.99, 1.0, 1.48749),  # 15
        (-3.748, 0.12, None),
        (3.54, 1.16, 1.497),
        (-5.952, 0.22, None),
        (-4.732, 0.42, 1.92286),
        (-90.467, 1.55, None),  # 20
        (INF, 0.4, 1.52287),
        (INF, 1.35, None),
        (INF, 1.2, 1.51633),
        (INF, 0.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7499226B2/embodiment-4")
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
