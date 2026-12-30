"""Symmetrical zoom lens for copying, 12 elements, magnification 0.264 to 3.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d19, d25
    1: (453.0266, 16.13, 16.13, 97.17095),
    2: (425.1676, 10.589, 10.589, 136.0886),
    3: (288.0147, 3.242, 3.242, 287.9514),
}


def rows(d6, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (43.18161, 1.99514, 1.6236),  # 1
        (70.30859, 5.45201, None),
        (-55.64474, 0.946, 1.55957),
        (33.95923, 1.23186, None),
        (36.53544, 3.45097, 1.53269),  # 5
        (167.11292, d6, None),
        (-538.71386, 2.46077, 1.69346),
        (-46.78787, 0.02358, None),
        (-895.93699, 0.72497, 1.66691),
        (52.6886, 0.85464, None),  # 10
        (60.71876, 1.71222, 1.66986),
        (INF, 1.89119, None),
        (INF, 1.89119, None),
        (INF, 1.71222, 1.66986),
        (-60.71876, 0.85464, None),  # 15
        (-52.6886, 0.72497, 1.66691),
        (895.93699, 0.02358, None),
        (46.78787, 2.46077, 1.69346),
        (538.71386, d19, None),
        (-167.11292, 3.45097, 1.53269),  # 20
        (-36.53544, 1.23186, None),
        (-33.95923, 0.946, 1.55957),
        (55.64474, 5.45201, None),
        (-70.30859, 1.99514, 1.6236),
        (-43.18161, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3973831A/embodiment-1")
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
