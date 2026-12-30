"""Zoom lens, 9 elements, 39 to 63 mm, f/4.1 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d16, d18
    1: (2.5, 15.773, 7.997363),
    2: (11.124, 6.279, 24.046266),
}


def rows(d4, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21.871, 1.7, 1.80518),  # 1
        (15.128, 0.0, None),
        (15.128, 7.153, 1.7725),
        (37.106, d4, None),
        (-30.522, 1.0, 1.834),  # 5
        (13.594, 0.0, None),
        (13.594, 1.899, 1.80518),
        (26.194, 0.1, None),
        (22.915, 1.84, 1.6968),
        (-93.592, 3.45, None),  # 10
        (57.698, 1.615, 1.6968),
        (-24.119, 1.269, None),
        (-11.799, 1.0, 1.80518),
        (-22.851, 0.299, None),
        (-51.164, 1.703, 1.71736),  # 15
        (-15.252, d16, None),
        (-16.633, 1.7, 1.6968),
        (-78.091, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4952038A/example-2")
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
