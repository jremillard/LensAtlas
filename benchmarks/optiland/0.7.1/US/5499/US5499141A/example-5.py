"""Zoom lens, 11 elements, 38.8 to 110.5 mm, f/4.1 to 8.2. Optiland 0.7.1.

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
    1: (1.9829, 3.763, 4.1545, 14.9653, 10.014459),
    2: (15.169, 6.2747, 1.6429, 1.7792, 51.854562),
}


def rows(d4, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (38.7385, 1.633, 1.80518),  # 1
        (21.3035, 0.628, None),
        (21.0319, 3.893, 1.6228),
        (-341.0792, d4, None),
        (-51.9442, 1.256, 1.77279),  # 5
        (17.0448, 2.888, 1.7552),
        (-133.8779, d7, None),
        (-19.9515, 1.256, 1.77279),
        (-151.1844, d9, None),
        (INF, 1.884, None),  # 10
        (89.4983, 2.009, 1.62041),
        (-28.8833, 0.126, None),
        (44.5675, 3.391, 1.5186),
        (-11.5129, 1.507, 1.80518),
        (-20.3434, d15, None),  # 15
        (-54.3667, 3.14, 1.80518),
        (-21.7045, 0.628, None),
        (-48.6549, 1.507, 1.84042),
        (-141.6808, 4.144, None),
        (-14.7784, 1.507, 1.77279),  # 20
        (-280.6453, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5499141A/example-5")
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
print(json.dumps(out))
