"""Magnifying endoscope objective, 7 elements, 1.48 to 1.825 mm, f/9.1 to 9.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.074  # no value depends on it

POSITIONS = {  # object distance, d6, d8
    1: (23.5, 3.26, 0.39),
    2: (10.5, 2.92, 0.72),
    3: (3.0, 1.53, 2.12),
}


def rows(d6, d8):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.45, 1.883),  # 1
        (1.886, 1.0, None),
        (INF, 0.57, 1.52287),
        (INF, 0.47, None),
        (-6.999, 2.75, 1.69895),  # 5
        (-3.383, d6, None),
        (3.92, 0.61, 1.883),
        (9.496, d8, None),
        (INF, 0.09, None),
        (33.957, 0.27, 1.84666),  # 10
        (1.805, 2.03, 1.51633),
        (-6.057, 0.08, None),
        (5.501, 1.09, 1.883),
        (3.662, 0.77, 1.801),
        (-15.338, 1.82, None),  # 15
        (INF, 2.0, 1.514),
        (INF, 0.0, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7499226B2/embodiment-3")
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
