"""Telephoto lens, 8 elements, 100 mm, f/2.9. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (98.669, 3.59, 1.62004),  # 1
    (-221.024, 0.279, None),
    (36.366, 4.798, 1.43387),
    (742.199, 0.478, None),
    (65.203, 3.569, 1.497),  # 5
    (-296.475, 0.449, None),
    (-248.696, 3.085, 1.80518),
    (65.468, 10.7, None),
    (-70.963, 2.588, 1.7495),
    (65.907, 5.163, None),  # 10
    (132.934, 3.097, 1.80518),
    (-55.244, 0.513, None),
    (306.877, 2.052, 1.6727),
    (72.011, 18.461, None),
    (11.824, 1.862, 1.8061),  # 15
    (10.145, 30.138455, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4545654A/example-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
