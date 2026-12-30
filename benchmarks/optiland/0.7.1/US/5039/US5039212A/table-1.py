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
    1: (303.027, 0.981, 16.563, 3.048, 3.048, 16.563, 0.981, 440.0935),
    2: (375.047, 0.5, 16.311, 0.3, 0.3, 16.311, 0.5, 375.0473),
    3: (440.177, 0.981, 16.563, 3.048, 3.048, 16.563, 0.981, 302.9852),
}


def rows(d2, d4, d6, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-50.531, 3.0, 1.56732),  # 1
        (455.308, d2, None),
        (161.83, 10.395, 1.72),
        (-61.27, d4, None),
        (-38.009, 3.0, 1.76182),  # 5
        (-43.993, d6, None),
        (INF, d7, None),
        (43.993, 3.0, 1.76182),
        (38.009, d9, None),
        (61.27, 10.395, 1.72),  # 10
        (-161.83, d11, None),
        (-455.308, 3.0, 1.56732),
        (50.531, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5039212A/table-1")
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
