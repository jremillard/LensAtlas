"""Zoom lens, 9 elements, 35.999 to 78.788 mm, f/3.6 to 7.8. Optiland 0.7.1.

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

POSITIONS = {  # d10, d16
    1: (12.2785, 9.062617),
    2: (6.3345, 27.24912),
    3: (2.9345, 50.01054),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (20.743, 3.3, 1.6228),  # 1
        (31.522, 2.5, None),
        (-18.0, 2.5, 1.76684),
        (14.722, 6.0, 1.56384),
        (-19.751, 0.6, None),  # 5
        (33.66, 4.5, 1.62041),
        (-20.547, 1.5, 1.86074),
        (-28.621, 2.39, None),
        (-100.0, 1.2, 1.6727),
        (-45.14, d10, None),  # 10
        (-32.208, 2.7, 1.80384),
        (-15.919, 1.8, None),
        (-15.418, 1.2, 1.80218),
        (-34.672, 2.1, None),
        (-15.712, 1.3, 1.80218),  # 15
        (-75.859, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-13")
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
