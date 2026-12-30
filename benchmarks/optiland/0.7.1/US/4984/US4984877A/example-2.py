"""Zoom lens, 8 elements, 39 to 90.15 mm, f/3.5 to 8.1. Optiland 0.7.1.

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

POSITIONS = {  # d6, d9, d15
    1: (3.85, 12.15, 9.849028),
    2: (4.15, 6.46, 28.277936),
    3: (3.85, 2.94, 54.659325),
}


def rows(d6, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (21.174, 2.31, 1.48749),  # 1
        (54.571, 2.0, None),
        (-21.345, 1.1, 1.83481),
        (-593.822, 0.39, None),
        (-61.623, 6.8, 1.68893),  # 5
        (-21.461, d6, None),
        (25.033, 4.42, 1.48749),
        (-11.895, 2.5, 1.80518),
        (-20.307, d9, None),
        (-63.691, 3.07, 1.80518),  # 10
        (-18.5, 1.3, None),
        (-20.631, 1.3, 1.834),
        (-108.408, 3.67, None),
        (-13.113, 1.4, 1.7725),
        (-50.254, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984877A/example-2")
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
