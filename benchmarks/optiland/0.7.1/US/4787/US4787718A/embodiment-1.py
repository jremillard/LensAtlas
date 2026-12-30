"""Zoom lens, 8 elements, 36.01 to 68.02 mm, f/2.88 to 5.26. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12, d16
    1: (6.4, 0.1, 13.96, 7.094407),
    2: (4.8, 1.7, 6.72, 20.84622),
    3: (3.5, 3.0, 1.55, 38.032691),
}


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (23.113, 2.23, 1.68893),  # 1
        (58.866, 1.41, None),
        (-24.831, 1.3, 1.7725),
        (50.218, d4, None),
        (69.328, 3.33, 1.5168),  # 5
        (-19.361, 0.1, None),
        (27.377, 3.52, 1.5168),
        (-23.292, 0.53, None),
        (-20.567, 1.3, 1.80518),
        (42.058, d10, None),  # 10
        (48.902, 2.79, 1.80518),
        (-51.243, d12, None),
        (-37.803, 2.9, 1.72342),
        (-22.682, 7.97, None),
        (-16.009, 1.5, 1.6935),  # 15
        (-629.69, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787718A/embodiment-1")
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
