"""Zoom lens for a copying machine, 208 to 220 mm, 1.5x to 0.64x. Optiland 0.7.1.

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
    1: (319.3, 4.8, 4.3, 4.3, 4.8, 494.12),
    2: (407.0, 0.7, 8.4, 8.4, 0.7, 406.42),
    3: (503.0, 5.8, 3.3, 3.3, 5.8, 310.42),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-123.28, 3.31, 1.516),  # 1
        (-361.83, d2, None),
        (64.43, 12.73, 1.717),
        (-180.59, 2.65, None),
        (-157.42, 2.97, 1.626),  # 5
        (50.62, 3.43, None),
        (118.27, 4.86, 1.723),
        (1383.3, d8, None),
        (INF, d9, None),
        (-1383.3, 4.86, 1.723),  # 10
        (-118.27, 3.43, None),
        (-50.62, 2.97, 1.626),
        (157.42, 2.65, None),
        (180.59, 12.73, 1.717),
        (-64.43, d15, None),  # 15
        (361.83, 3.31, 1.516),
        (123.28, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4624555A/example")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
