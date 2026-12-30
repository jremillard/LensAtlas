"""Endoscope zoom objective, 8 elements, 1.32 to 1.67 mm, f/7 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.066  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (13.0, 0.935, 0.381),
    2: (2.36, 0.055, 1.261),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.44, 1.883),  # 1
        (1.766, 0.627, None),
        (-4.105, 0.44, 1.72916),
        (4.637, 0.66, 1.92286),
        (-5.327, d5, None),  # 5
        (INF, 0.088, None),
        (1.481, 0.55, 1.883),
        (1.956, 0.275, None),
        (14.462, 0.33, 1.92286),
        (1.04, 0.66, 1.883),  # 10
        (-2.112, d11, None),
        (-1.13, 0.44, 1.883),
        (-1.923, 0.057, None),
        (2.667, 0.66, 1.84666),
        (8.298, 0.6, None),  # 15
        (INF, 1.32, 1.51407),
        (INF, 0.25, 1.51),
        (INF, 0.047, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10036883B2/example-3")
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
