"""Endoscope zoom objective, 9 elements, 1.39 to 1.79 mm, f/8 to 9.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.069  # no value depends on it

POSITIONS = {  # object distance, d5, d13
    1: (10.0, 1.074, 0.355),
    2: (2.37, 0.12, 1.309),
}


def rows(d5, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.473, 1.883),  # 1
        (1.17, 0.442, 1.84666),
        (2.165, 0.49, None),
        (-2.128, 0.709, 1.84666),
        (-2.381, d5, None),  # 5
        (INF, 0.094, None),
        (3.849, 0.709, 1.883),
        (-5.045, 0.059, None),
        (-1.485, 0.591, 1.883),
        (-1.416, 0.236, None),  # 10
        (-36.933, 0.355, 1.84666),
        (1.278, 0.675, 1.7725),
        (-4.247, d13, None),
        (-1.415, 0.473, 1.816),
        (-2.275, 0.059, None),  # 15
        (4.14, 0.709, 1.84666),
        (21.595, 0.62, None),
        (INF, 1.182, 1.51407),
        (INF, 0.355, 1.51),
        (INF, 0.052, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10036883B2/example-7")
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
