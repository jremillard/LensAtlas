"""Zoom lens for a microfilm reader, 25.9 to 33.8 mm, F/2.8 to F/3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16
    1: (1335.8, 3.2, 15.4413),
    2: (1307.6, 5.857, 9.3283),
    3: (1324.9, 8.516, 4.6401),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (25.51, 3.5, 1.834),  # 1
        (-92.188, 0.0, None),
        (INF, 2.0, None),
        (-14.978, 1.8, 1.721),
        (31.2, 2.5, None),  # 5
        (-104.566, 2.5, 1.713),
        (-16.265, 0.1, None),
        (49.696, 1.0, 1.67339),
        (13.787, 4.3, 1.6583),
        (-27.797, d10, None),  # 10
        (-24.367, 2.0, 1.80518),
        (-16.128, 3.0, None),
        (-14.036, 1.1, 1.717),
        (15.154, 0.335, None),
        (15.256, 2.6, 1.671),  # 15
        (318.607, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4887891A/table-1")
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
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
