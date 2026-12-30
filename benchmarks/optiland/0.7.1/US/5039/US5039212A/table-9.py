"""Zoom copying lens, 6 single lenses, 200 mm at 1 : 1, f/7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d4, d6, d7, d9, d11, d13
    1: (306.946, 1.16, 12.315, 0.3, 0.3, 12.315, 1.16, 444.0393),
    2: (375.161, 0.5, 12.976, 0.624, 0.624, 12.976, 0.5, 375.16),
    3: (444.123, 1.16, 12.315, 0.3, 0.3, 12.315, 1.16, 306.9042),
}


def rows(d2, d4, d6, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-57.532, 3.0, 1.56732),  # 1
        (-655.321, d2, None),
        (226.534, 8.714, 1.72),
        (-67.409, d4, None),
        (-47.193, 8.175, 1.76182),  # 5
        (-61.452, d6, None),
        (INF, d7, None),
        (61.452, 8.175, 1.76182),
        (47.193, d9, None),
        (67.409, 8.714, 1.72),  # 10
        (-226.534, d11, None),
        (655.321, 3.0, 1.56732),
        (57.532, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5039212A/table-9")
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
