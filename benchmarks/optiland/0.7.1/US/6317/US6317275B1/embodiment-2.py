"""Camera lens, 9 elements, 148.5 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d11
    1: (INF, 9.19, 22.28),
    2: (6028.2, 11.91, 19.56),
    3: (1187.7, 24.6, 6.87),
}


def rows(d8, d11):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (134.156, 5.91, 1.60311),  # 1
        (-12805.839, 0.2, None),
        (47.838, 7.33, 1.618),
        (105.735, 0.2, None),
        (39.971, 7.01, 1.618),  # 5
        (96.984, 0.28, None),
        (107.696, 3.45, 1.64769),
        (27.846, d8, None),
        (505.01, 3.19, 1.80518),
        (-241.61, 3.0, 1.65844),  # 10
        (60.895, d11, None),
        (-67.959, 3.0, 1.57501),
        (43.747, 8.25, 1.56883),
        (-68.712, 10.41, None),
        (93.937, 4.42, 1.70154),  # 15
        (929.932, 74.085323, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317275B1/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
