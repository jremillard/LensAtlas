"""Zoom lens, 9 elements, 1 to 2.11 mm, f/1.4 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d6, d19
    1: (4.606, 1.792, 1.437746),
    2: (0.856, 0.556, 2.674238),
}


def rows(d5, d6, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (13.646, 0.278, 1.834),  # 1
        (2.204, 1.261, None),
        (-6.982, 0.25, 1.48749),
        (3.271, 0.667, 1.84666),
        (14.261, d5, None),  # 5
        (INF, d6, None),
        (-24.047, 0.417, 1.713),
        (-3.749, 0.028, None),
        (3.108, 0.683, 1.8061),
        (13.101, 0.283, None),  # 10
        (-3.279, 0.25, 1.80518),
        (6.066, 0.656, None),
        (31.476, 0.642, 1.801),
        (-3.25, 0.028, None),
        (3.693, 0.25, 1.84666),  # 15
        (1.84, 1.258, 1.497),
        (-11.324, 0.0, None),
        (INF, 0.972, 1.49782),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6683730B2/embodiment-2")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
