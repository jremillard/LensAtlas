"""Zoom lens, 8 elements, 29 to 77.11 mm, f/4.7 to 6. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16
    1: (37.8, 47.87212),
    2: (12.95, 72.663147),
    3: (5.0, 93.746894),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (95.869, 3.74, 1.62096),  # 1
        (787.176, 0.1, None),
        (78.962, 1.8, 1.8061),
        (18.795, 6.99, None),
        (540.76, 1.6, 1.62299),  # 5
        (36.38, 3.29, None),
        (28.778, 3.64, 1.74077),
        (68.928, d8, None),
        (46.964, 3.9, 1.51633),
        (-46.964, 0.1, None),  # 10
        (18.657, 3.65, 1.59551),
        (65.626, 1.99, None),
        (-116.5, 7.0, 1.80518),
        (18.746, 3.21, None),
        (119.287, 3.1, 1.56732),  # 15
        (-30.346, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6078435A/embodiment-3")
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
