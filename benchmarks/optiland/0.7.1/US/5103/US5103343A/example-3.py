"""Zoom lens, 10 elements, 10.3 to 29.1 mm, f/2.5 to 2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.51  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (2.41, 11.39, 3.41, 1.8, 5.586047),
    2: (8.46, 5.34, 2.03, 3.18, 5.586134),
    3: (12.29, 1.52, 4.81, 0.4, 5.584338),
}


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (111.661, 1.2, 1.80518),  # 1
        (24.066, 3.8, 1.60311),
        (-91.735, 0.15, None),
        (18.137, 2.8, 1.83481),
        (50.183, d5, None),  # 5
        (-2132.657, 0.8, 1.7725),
        (6.976, 2.29, None),
        (-502.571, 0.8, 1.816),
        (13.652, 0.15, None),
        (10.393, 1.8, 1.84666),  # 10
        (35.684, d11, None),
        (INF, d12, None),
        (50.451, 2.0, 1.834),
        (-20.393, 0.15, None),
        (7.388, 2.5, 1.62299),  # 15
        (-9776.203, 0.31, None),
        (-50.802, 2.8, 1.84666),
        (6.361, 2.13, None),
        (21.139, 2.0, 1.71299),
        (-22.616, d20, None),  # 20
        (INF, 6.0, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5103343A/example-3")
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
