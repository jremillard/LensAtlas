"""Endoscope zoom objective, 8 elements, 1 to 1.24 mm, f/8 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (12.0, 0.834, 0.557),
    2: (2.47, 0.39, 1.001),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.357, 1.883),  # 1
        (1.188, 0.509, None),
        (7.048, 0.357, 1.72916),
        (0.785, 0.357, 1.84666),
        (3.039, d5, None),  # 5
        (INF, 0.072, None),
        (1.892, 0.447, 1.883),
        (28.548, 0.271, None),
        (13.741, 0.267, 1.92286),
        (1.075, 0.536, 1.816),  # 10
        (-1.424, d11, None),
        (-0.866, 0.267, 1.816),
        (-2.251, 0.045, None),
        (-17.329, 0.442, 1.84666),
        (-1.982, 0.558, None),  # 15
        (INF, 0.745, 1.51407),
        (INF, 0.267, 1.51),
        (INF, 0.07, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10036883B2/example-1")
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
