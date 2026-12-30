"""Zoom lens for a copying machine, 8 elements, magnification 0.5 to 2, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (525.502, 12.232, 7.768, 4.897, 15.103, 238.4134),
    2: (456.767, 4.234, 15.766, 14.27, 5.73, 307.1437),
    3: (381.957, 2.0, 18.0, 18.0, 2.0, 381.9561),
    4: (307.188, 5.73, 14.27, 15.766, 4.234, 456.6783),
    5: (238.413, 15.103, 4.897, 7.768, 12.232, 525.5038),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-1632.519, 3.463, 1.58144),  # 1
        (238.107, d2, None),
        (44.4, 10.0, 1.744),
        (141.792, 2.5, None),
        (223.222, 3.03, 1.62588),  # 5
        (35.949, 3.169, None),
        (69.437, 4.762, 1.67003),
        (267.275, d8, None),
        (INF, d9, None),
        (-267.275, 4.762, 1.67003),  # 10
        (-69.437, 3.169, None),
        (-35.949, 3.03, 1.62588),
        (-223.222, 2.5, None),
        (-141.792, 10.0, 1.744),
        (-44.4, d15, None),  # 15
        (-238.107, 3.463, 1.58144),
        (1632.519, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4805999A/table-2")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
print(json.dumps(out))
