"""Telephoto lens, 12 elements, 195 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d15, d22
    1: (INF, 5.1, 10.4923, 59.848993),
    2: (1685.4, 14.3665, 1.2258, 59.878493),
}


def rows(d10, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (112.373, 14.0, 1.44679),  # 1
        (634.973, 0.3, None),
        (100.557, 18.0, 1.44679),
        (2343.087, 0.3, None),
        (84.18, 17.0, 1.44679),  # 5
        (-509.858, 4.0, 1.72),
        (123.04, 16.59, None),
        (62.303, 3.0, 1.744),
        (32.7, 16.0, 1.49782),
        (114.57, d10, None),  # 10
        (492.13, 3.0, 1.5186),
        (39.547, 9.0, None),
        (-129.752, 6.0, 1.80454),
        (-38.25, 3.0, 1.6968),
        (88.691, d15, None),  # 15
        (INF, 1.2, None),
        (154.926, 4.2, 1.6968),
        (-121.58, 2.4, None),
        (-52.065, 3.0, 1.75692),
        (-89.553, 5.0, None),  # 20
        (141.244, 5.4, 1.64),
        (-87.541, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7411745B2/example-4")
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
