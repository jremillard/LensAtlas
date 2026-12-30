"""Projection zoom lens, 5 elements, 22.19 to 24.41 mm, f/2.4 to 2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d10, d13
    1: (33.44, 23.29, -0.005560376),
    2: (28.51, 24.71, -0.006259259),
    3: (34.22, 23.29, -0.005699962),
    4: (29.29, 24.71, -0.00642815),
}


def rows(d2, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (131.1194, 1.5, 1.67003),  # 1
        (23.6836, d2, None),
        (153.5265, 3.66, 1.7725),
        (-44.9831, 0.2, None),
        (17.2971, 6.29, 1.67003),  # 5
        (30.1714, 5.16, None),
        (-33.5518, 5.36, 1.78472),
        (17.1668, 0.44, None),
        (28.3402, 4.71, 1.7725),
        (-21.63, d10, None),  # 10
        (INF, 1.05, 1.5168),
        (INF, 0.7, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9122043B2/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
