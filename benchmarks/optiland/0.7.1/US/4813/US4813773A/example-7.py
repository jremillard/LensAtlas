"""Zoom copying lens, 5 elements, 197.94 mm at 1 : 1, f/7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d10
    1: (377.211, 3.0, 3.33, 376.4276),
    2: (460.71, 6.25, 6.94, 286.0773),
}


def rows(d2, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-79.419, 2.8, 1.58267),  # 1
        (-192.144, d2, None),
        (68.193, 7.5, 1.7),
        (-104.152, 7.49, None),
        (-55.476, 4.76, 1.62588),  # 5
        (55.476, 7.49, None),
        (104.152, 7.5, 1.7),
        (-68.193, d8, None),
        (192.144, 2.8, 1.58267),
        (79.419, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4813773A/example-7")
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
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
