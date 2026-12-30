"""Zoom lens, 11 elements, 1 to 1.589 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (1.258, 0.0288, 1.537961),
    2: (0.2649, 0.0912, 2.012106),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (5.254, 0.0815, 1.72342),  # 1
        (1.1981, 0.3014, None),
        (-64.0574, 0.1935, 1.80518),
        (-1.7706, 0.0611, 1.51118),
        (2.17, d5, None),  # 5
        (4.3124, 0.0815, 1.72),
        (1.2007, 0.4016, 1.6485),
        (-1.4631, 0.0766, None),
        (1.1928, 0.0652, 1.72342),
        (0.6313, d10, None),  # 10
        (0.6403, 0.0978, 1.804),
        (3.7617, 0.057, None),
        (-0.8881, 0.0468, 1.744),
        (0.5475, 0.4244, 1.67003),
        (-0.8106, 0.0815, None),  # 15
        (3.7634, 0.0615, 1.78472),
        (0.842, 0.0619, None),
        (3.9741, 0.0823, 1.58921),
        (-1.5948, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4170402A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_I"] = focal_length(build(table[0:5]))
out["f_II"] = focal_length(build(table[5:10]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["f_III"] = None  # this program cannot calculate it
print(json.dumps(out))
