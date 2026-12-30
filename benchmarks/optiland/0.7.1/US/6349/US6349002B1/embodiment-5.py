"""Zoom lens, 6 elements, 7.2 to 14.311 mm, f/3.51 to 4.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (15.76, 1.0, 3.968573),
    2: (9.72917, 7.03083, 3.292624),
    3: (5.54094, 11.21906, 3.56546),
}


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (37.7058, 2.2, 1.80518),  # 1
        (-118.7295, 1.0, 1.713),
        (9.5064, d3, None),
        (INF, 0.8, None),
        (6.3386, 2.5, 1.7481),  # 5
        (-26.3063, 2.2, None),
        (-5.1115, 0.9, 1.80518),
        (9.3344, 0.6, None),
        (INF, 2.5, 1.79631),
        (-7.0714, d10, None),  # 10
        (13.9396, 2.8, 1.58913),
        (-32.8863, 0.5, None),
        (INF, 3.34, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6349002B1/embodiment-5")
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
