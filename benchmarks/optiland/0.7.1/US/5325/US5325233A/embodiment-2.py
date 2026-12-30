"""Zoom lens, 10 elements, 72 to 204 mm, f/4.1 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d10, d15, d19
    1: (0.8549, 13.7406, 30.6538, 19.3116, 48.652231),
    2: (24.4941, 15.2253, 13.6228, 11.2187, 72.297975),
    3: (40.2659, 18.3728, 4.1957, 1.7264, 88.075803),
}


def rows(d4, d8, d10, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (52.977, 2.0, 1.80518),  # 1
        (37.217, 0.5, None),
        (38.774, 7.0, 1.5168),
        (-273.833, d4, None),
        (INF, 1.5, 1.6968),  # 5
        (21.608, 1.0, None),
        (22.8, 3.0, 1.69895),
        (64.302, d8, None),
        (-43.117, 1.5, 1.7481),
        (-103.293, d10, None),  # 10
        (270.461, 3.0, 1.6935),
        (-45.926, 0.2, None),
        (43.718, 5.0, 1.5186),
        (-36.08, 1.7, 1.80518),
        (-201.171, d15, None),  # 15
        (80.888, 3.5, 1.75692),
        (-43.802, 1.0, None),
        (-43.117, 1.5, 1.74443),
        (28.12, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5325233A/embodiment-2")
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
