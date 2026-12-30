"""Zoom lens, 18 elements, 72.1 to 193.9 mm, f/2.924. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d17, d22, d35
    1: (8.62, 1.5, 36.7, 12.22, 53.38037),
    2: (26.51, 12.82, 18.29, 1.42, 53.38748),
    3: (33.11, 17.0, 1.03, 7.9, 53.39397),
}


def rows(d6, d10, d17, d22, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (225.542, 2.5, 1.7495),  # 1
        (104.642, 0.28, None),
        (108.61, 9.27, 1.497),
        (-265.354, 0.1, None),
        (75.092, 4.7, 1.497),  # 5
        (140.045, d6, None),
        (59.544, 1.6, 1.84666),
        (49.09, 0.99, None),
        (54.762, 7.79, 1.52542),
        (1743.971, d10, None),  # 10
        (-530.206, 1.4, 1.83481),
        (37.558, 5.68, None),
        (-79.17, 1.4, 1.48749),
        (40.477, 5.04, 1.84666),
        (2687.975, 2.31, None),  # 15
        (-69.555, 1.4, 1.713),
        (-2323.188, d17, None),
        (221.017, 3.19, 1.60311),
        (-138.222, 0.15, None),
        (1868.115, 5.61, 1.497),  # 20
        (-44.515, 1.4, 1.834),
        (-84.287, d22, None),
        (50.371, 3.37, 1.788),
        (96.72, 3.4, None),
        (INF, 7.83, None),  # 25
        (35.719, 6.29, 1.497),
        (364.987, 0.18, None),
        (426.065, 4.23, 1.64769),
        (30.169, 18.38, None),
        (564.115, 3.7, 1.62374),  # 30
        (-75.863, 14.24, None),
        (-41.096, 1.8, 1.834),
        (-79.119, 0.15, None),
        (88.271, 3.22, 1.83481),
        (631.452, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537259A/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
