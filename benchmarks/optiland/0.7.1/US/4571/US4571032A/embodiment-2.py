"""Zoom part with a virtual image for a lens array, f = -14 to -40 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12
    1: (1.436, 16.0, -23.71),
    2: (11.475, 8.863, -23.71),
    3: (14.487, 2.745, -23.71),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (112.031, 2.0, 1.80518),  # 1
        (37.259, 7.52, 1.58913),
        (-76.41, 0.12, None),
        (25.085, 4.51, 1.62299),
        (67.808, d5, None),  # 5
        (-953.365, 0.9, 1.58913),
        (11.473, 3.24, None),
        (-19.418, 0.72, 1.58913),
        (14.172, 2.69, 1.80518),
        (72.777, d10, None),  # 10
        (-29.991, 1.0, 1.51633),
        (1318.117, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4571032A/embodiment-2")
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
