"""Telephoto lens, 13 elements, 195 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16, d23
    1: (INF, 5.5, 15.5239, 59.460973),
    2: (1679.5, 15.0995, 5.9244, 59.442073),
}


def rows(d10, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (104.204, 20.0, 1.49782),  # 1
        (-630.89, 0.3, None),
        (88.701, 21.0, 1.49782),
        (-270.095, 4.0, 1.7481),
        (128.345, 15.39, None),  # 5
        (71.441, 8.0, 1.44679),
        (174.32, 1.0, None),
        (74.005, 3.0, 1.7481),
        (34.121, 15.0, 1.49782),
        (126.546, d10, None),  # 10
        (-957.711, 4.8, 1.80454),
        (-100.138, 3.0, 1.51454),
        (55.554, 8.0, None),
        (-109.151, 6.0, 1.80384),
        (-51.923, 3.0, 1.6228),  # 15
        (54.98, d16, None),
        (INF, 1.2, None),
        (111.154, 4.5, 1.7481),
        (-121.699, 2.7, None),
        (-49.128, 3.0, 1.72825),  # 20
        (-104.898, 8.0, None),
        (413.276, 5.0, 1.64),
        (-69.215, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7411745B2/example-3")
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
print(json.dumps(out))
