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
    1: (7.0, 11.0, 12.65),
    2: (39.17, 5.03, 17.25),
}


def rows(d6, d10, d16):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (81.54, 10.07, 1.729),  # 1
        (681.41, 0.0, None),
        (72.09, 3.18, 1.804),
        (34.67, 8.54, None),
        (331.57, 2.1, 1.729),  # 5
        (32.26, d6, None),
        (-8849.16, 6.41, 1.816),
        (-67.01, 3.29, None),
        (-316.34, 2.1, 1.606),
        (30.82, d10, None),  # 10
        (183.78, 2.1, 1.532),
        (40.09, 1.42, None),
        (55.75, 8.64, 1.75),
        (-78.09, 1.37, None),
        (-55.1, 10.0, 1.439),  # 15
        (-122.71, d16, None),
        (-113.4, 10.0, 1.487),
        (-35.2, 57.14, None),
        (75.84, 9.33, 1.487),
        (-48.81, 0.0, None),  # 20
        (-48.81, 2.1, 1.835),
        (41.65, 0.0, None),
        (41.65, 10.07, 1.487),
        (-51.48, 0.0, None),
        (45.9, 10.0, 1.487),  # 25
        (-103.46, 47.78117, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6449101B1/lens-w")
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
