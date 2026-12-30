"""Endoscope zoom objective, 8 elements, 1.43 to 1.67 mm, f/6.1 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.071  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (14.0, 2.079, 0.496),
    2: (3.0, 1.362, 1.213),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.484, 1.883),  # 1
        (2.18, 0.634, None),
        (-2.42, 0.363, 1.7725),
        (-6.561, 0.726, 1.84666),
        (-3.132, d5, None),  # 5
        (INF, 0.097, None),
        (2.319, 0.726, 1.883),
        (7.116, 0.804, None),
        (16.804, 0.363, 1.84666),
        (1.246, 0.757, 1.7725),  # 10
        (-3.387, d11, None),
        (-1.384, 0.484, 1.816),
        (-1.964, 0.061, None),
        (2.802, 0.726, 1.84666),
        (4.195, 0.852, None),  # 15
        (INF, 0.786, 1.51407),
        (INF, 0.363, 1.51),
        (INF, 0.074, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10036883B2/example-4")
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
