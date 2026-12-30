"""Zoom lens, 11 elements, 39.2 to 111.7 mm, f/4.1 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d9, d15, d21
    1: (2.0053, 3.8056, 4.2014, 15.1344, 10.128168),
    2: (11.543, 5.0756, 2.9314, 4.8474, 37.209634),
    3: (15.3403, 6.3456, 1.6614, 1.7994, 52.445856),
}


def rows(d4, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (39.1761, 1.651, 1.80518),  # 1
        (21.5442, 0.635, None),
        (21.2695, 3.937, 1.6228),
        (-344.9316, d4, None),
        (-52.531, 1.27, 1.77279),  # 5
        (17.2373, 2.921, 1.7552),
        (-135.3903, d7, None),
        (-20.1769, 1.27, 1.77279),
        (-152.8922, d9, None),
        (INF, 1.905, None),  # 10
        (90.5093, 2.032, 1.62041),
        (-29.2096, 0.127, None),
        (45.0709, 3.429, 1.5186),
        (-11.643, 1.524, 1.80518),
        (-20.5732, d15, None),  # 15
        (-54.9808, 3.175, 1.80518),
        (-21.9497, 0.635, None),
        (-49.2045, 1.524, 1.84042),
        (-143.2813, 4.191, None),
        (-14.9454, 1.524, 1.77279),  # 20
        (-283.9813, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5499141A/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
