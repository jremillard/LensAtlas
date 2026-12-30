"""Zoom lens, 10 elements, 7.64 to 25.76 mm, f/2.5 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (1.41, 13.55, 5.36, 2.4, 1.154481),
    2: (9.31, 5.65, 2.9, 4.86, 1.152939),
    3: (12.7, 2.26, 1.2, 6.56, 1.156069),
}


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (89.644, 1.3, 1.80518),  # 1
        (30.333, 4.0, 1.51633),
        (-261.567, 0.15, None),
        (21.809, 2.9, 1.6968),
        (94.496, d5, None),  # 5
        (-151.325, 1.0, 1.7725),
        (8.57, 1.73, None),
        (38.912, 0.8, 1.7725),
        (11.546, 1.27, None),
        (11.5, 1.8, 1.84666),  # 10
        (25.824, d11, None),
        (INF, d12, None),
        (-345.031, 2.5, 1.56732),
        (-15.534, 0.15, None),
        (8.461, 2.5, 1.7725),  # 15
        (-74.804, 1.5, None),
        (-18.059, 4.8, 1.84666),
        (6.373, 0.78, None),
        (12.287, 2.4, 1.62299),
        (-14.989, d20, None),  # 20
        (INF, 6.45, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4991942A/example-6")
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
