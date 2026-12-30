"""Microfilm camera lens 54.4 mm, F/6, for 14 to 36 times smaller pictures. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d20
    1: (775.7, 43.786),
    2: (1101.59, 42.619),
    3: (1319.5, 42.167),
    4: (1965.0, 41.417),
}


def rows(d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 4.0, 1.523),  # 1
        (INF, 0.5, None),
        (52.317, 2.45, 1.51742),
        (23.982, 14.47, None),
        (24.69, 5.88, 1.51835),  # 5
        (16.85, 3.61, None),
        (26.243, 11.16, 1.757),
        (-27.309, 2.98, 1.52642),
        (240.89, 3.19, None),
        (INF, 0.77, None),  # 10
        (-42.191, 1.14, 1.72022),
        (19.868, 5.62, 1.67003),
        (47.991, 1.75, None),
        (67.586, 2.29, 1.67003),
        (INF, 3.15, 1.67),  # 15
        (-22.259, 7.82, None),
        (-17.305, 1.04, 1.67),
        (-24.324, 0.5, None),
        (INF, 3.81, 1.523),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3994575A/example-1")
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
out["f"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
out["magnification_4"] = magnification(lens)
print(json.dumps(out))
