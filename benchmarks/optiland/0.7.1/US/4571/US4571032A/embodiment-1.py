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
    1: (1.791, 16.0, -23.644),
    2: (11.81, 4.199, -21.863),
    3: (15.623, 2.186, -23.663),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (103.693, 2.0, 1.80518),  # 1
        (36.803, 7.44, 1.58913),
        (-90.863, 0.12, None),
        (27.115, 4.4, 1.58913),
        (96.972, d5, None),  # 5
        (-921.159, 0.9, 1.62299),
        (11.497, 3.38, None),
        (-18.128, 0.9, 1.51633),
        (15.291, 2.63, 1.80518),
        (76.146, d10, None),  # 10
        (-29.991, 1.0, 1.51633),
        (375.056, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4571032A/embodiment-1")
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
