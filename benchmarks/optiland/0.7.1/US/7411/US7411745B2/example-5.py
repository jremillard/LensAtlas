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
    1: (INF, 2.2542, 14.6713, 58.396342),
    2: (1681.4, 11.4112, 5.5143, 58.673842),
}


def rows(d10, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (149.264, 14.5, 1.44679),  # 1
        (-521.402, 0.3, None),
        (100.946, 19.0, 1.49782),
        (-521.111, 4.0, 1.80411),
        (206.174, 0.3, None),  # 5
        (75.0, 13.0, 1.44679),
        (224.616, 20.5, None),
        (78.529, 3.0, 1.7481),
        (34.031, 16.0, 1.49782),
        (157.98, d10, None),  # 10
        (1149.808, 5.5, 1.65844),
        (-93.571, 3.0, 1.48749),
        (46.808, 8.0, None),
        (-106.788, 4.0, 1.80518),
        (-63.094, 2.5, 1.6172),  # 15
        (55.618, d16, None),
        (INF, 1.2, None),
        (105.988, 5.0, 1.6968),
        (-99.126, 2.5, None),
        (-53.922, 3.0, 1.75692),  # 20
        (-149.832, 5.0, None),
        (214.832, 5.0, 1.64),
        (-74.855, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7411745B2/example-5")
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
