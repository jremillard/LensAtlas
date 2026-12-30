"""Zoom lens for a copying machine, 8 elements, magnification 0.5 to 2, f/6.3. Optiland 0.7.1.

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
    1: (519.322, 10.945, 9.055, 6.195, 13.805, 233.2733),
    2: (451.028, 2.794, 17.206, 15.711, 4.284, 301.5856),
    3: (376.297, 0.5, 19.5, 19.5, 0.5, 376.2964),
    4: (301.617, 4.289, 15.711, 17.206, 2.794, 450.9312),
    5: (233.273, 13.805, 6.195, 9.055, 10.945, 519.3231),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-214.792, 3.516, 1.57501),  # 1
        (4704.773, d2, None),
        (57.788, 13.431, 1.744),
        (-430.213, 4.033, None),
        (-230.859, 2.979, 1.62004),  # 5
        (44.928, 2.448, None),
        (94.978, 5.168, 1.66892),
        (802.529, d8, None),
        (INF, d9, None),
        (-802.529, 5.168, 1.66892),  # 10
        (-94.978, 2.448, None),
        (-44.928, 2.979, 1.62004),
        (230.859, 4.033, None),
        (430.213, 13.431, 1.744),
        (-57.788, d15, None),  # 15
        (-4704.773, 3.516, 1.57501),
        (214.792, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4805999A/table-1")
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
