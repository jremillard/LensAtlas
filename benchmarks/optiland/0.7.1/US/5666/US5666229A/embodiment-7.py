"""Zoom lens for a compact camera, 10 elements, 38.6251 to 110.001 mm, f/3.8 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10, d14, d20
    1: (2.125, 3.875, 2.5001, 16.0323, 9.7235),
    2: (16.6571, 1.375, 5.0001, 1.5, 51.2989),
}


def rows(d4, d8, d10, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (29.1906, 1.5, 1.80518),  # 1
        (19.8695, 0.625, None),
        (19.0287, 4.125, 1.5168),
        (-469.2893, d4, None),
        (-22.3572, 1.25, 1.79668),  # 5
        (16.25, 0.875, None),
        (17.1715, 2.125, 1.80518),
        (79.1521, d8, None),
        (162.6674, 1.875, 1.717),
        (-29.1933, d10, None),  # 10
        (INF, 1.875, None),
        (57.5046, 4.83, 1.5186),
        (-10.284, 1.5, 1.80518),
        (-17.893, d14, None),
        (-142.9014, 3.125, 1.80518),  # 15
        (-26.3479, 0.125, None),
        (-45.0584, 1.375, 1.84042),
        (-300.5798, 3.715, None),
        (-18.1606, 1.5, 1.77279),
        (341.6306, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-7")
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
