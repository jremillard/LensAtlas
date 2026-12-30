"""Telephoto lens, 13 elements, 199.997 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d8, d14
    1: (INF, 6.6433, 5.14048, 45.12495),
    2: (480.36, 14.2099, 17.75138, 32.51405),
    3: (272.36, 6.6433, 37.14078, 13.12465),
}


def rows(d5, d8, d14):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (197.7383, 2.5, 1.80384),  # 1
        (85.6098, 7.0, 1.49782),
        (-206.2828, 0.3, None),
        (71.6067, 6.0, 1.49782),
        (431.0537, d5, None),  # 5
        (79.0168, 2.5, 1.79631),
        (39.9554, 8.8, 1.60311),
        (478.742, d8, None),
        (196.4322, 2.0, 1.6228),
        (31.4573, 5.0, 1.80384),  # 10
        (62.3232, 3.7, None),
        (-105.6139, 4.0, 1.80518),
        (-58.945, 2.0, 1.62041),
        (49.1628, d14, None),
        (1206.1834, 2.0, 1.68893),  # 15
        (69.6055, 6.0, 1.62041),
        (-59.1728, 46.5, None),
        (-72.7684, 2.5, 1.77279),
        (-436.1421, 0.4, None),
        (86.7935, 6.0, 1.54814),  # 20
        (799.3808, 58.80843, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5751485A/embodiment-7")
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
