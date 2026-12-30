"""Endoscope zoom objective, 8 elements, 1.06 to 1.44 mm, f/5.6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.053  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (9.99, 1.778, 0.537),
    2: (1.93, 0.868, 1.447),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.364, 1.883),  # 1
        (1.584, 0.552, None),
        (-2.222, 0.273, 1.7725),
        (10.497, 0.546, 1.84666),
        (-2.655, d5, None),  # 5
        (INF, 0.073, None),
        (1.256, 0.546, 1.883),
        (1.344, 0.25, None),
        (2.564, 0.273, 1.92286),
        (1.036, 0.446, 1.72916),  # 10
        (-2.46, d11, None),
        (-1.018, 0.364, 1.816),
        (-1.438, 0.187, None),
        (2.319, 0.546, 1.84666),
        (4.873, 0.444, None),  # 15
        (INF, 0.81, 1.51407),
        (INF, 0.346, 1.51),
        (INF, 0.065, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10036883B2/example-5")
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
