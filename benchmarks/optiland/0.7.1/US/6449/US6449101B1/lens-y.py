"""Zoom projection lens with a long back focus, F/2.1. Optiland 0.7.1.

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
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d6, d10, d16
    1: (7.55, 13.89, 4.32),
    2: (41.01, 4.93, 8.63),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (77.36, 10.13, 1.729),  # 1
        (452.01, 0.0, None),
        (63.34, 3.77, 1.804),
        (32.23, 9.61, None),
        (3836.59, 2.1, 1.729),  # 5
        (36.72, d6, None),
        (-226.55, 5.5, 1.816),
        (-56.39, 0.0, None),
        (-204.82, 2.1, 1.606),
        (37.76, d10, None),  # 10
        (162.5, 2.1, 1.532),
        (30.22, 0.82, None),
        (34.2, 9.59, 1.75),
        (-86.49, 3.59, None),
        (-31.03, 10.0, 1.439),  # 15
        (-52.75, d16, None),
        (-74.88, 9.38, 1.487),
        (-34.99, 39.15, None),
        (219.55, 7.36, 1.487),
        (-30.17, 0.0, None),  # 20
        (-30.17, 2.1, 1.835),
        (60.55, 0.0, None),
        (60.55, 7.87, 1.487),
        (-54.71, 0.0, None),
        (110.22, 8.23, 1.487),  # 25
        (-46.7, 5.28, None),
        (56.93, 10.0, 1.487),
        (302.99, 40.55441, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6449101B1/lens-y")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_shift"] = focus(lens)
print(json.dumps(out))
