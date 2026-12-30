"""Lens with several focus positions, 9 elements, 85 to 84.51 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d16, d18
    1: (8.39, 2.13, 38.988228),
    2: (1.39, 3.21, 44.919136),
}


def rows(d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (51.703, 4.74, 1.6968),  # 1
        (129.933, 0.07, None),
        (38.602, 4.24, 1.6968),
        (66.211, 2.75, None),
        (79.762, 1.4, 1.6668),  # 5
        (29.374, 12.38, None),
        (23.999, 4.1, 1.56873),
        (144.343, 2.31, None),
        (-112.419, 1.2, 1.60562),
        (25.214, 7.4, None),  # 10
        (137.993, 1.2, 1.80518),
        (41.27, 0.37, None),
        (39.718, 5.7, 1.834),
        (-63.323, d14, None),
        (-51.043, 3.84, 1.8061),  # 15
        (-26.454, d16, None),
        (-23.169, 1.19, 1.60717),
        (-99.497, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-12")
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
