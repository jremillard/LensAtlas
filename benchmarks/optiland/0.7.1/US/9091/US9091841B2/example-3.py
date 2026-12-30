"""Zoom lens, 21 elements, 81.6 to 392 mm, f/4.59 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d20, d22, d28, d36
    1: (8.441, 59.847, 17.93, 26.917, 16.815, 45.837568),
    2: (49.813, 22.57, 17.586, 9.136, 23.327, 53.360698),
    3: (58.145, 3.383, 23.344, 2.573, 26.47, 61.874523),
}


def rows(d7, d15, d20, d22, d28, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (320.893, 2.5, 1.90366),  # 1
        (112.834, 6.507, 1.49782),
        (-3554.736, 0.1, None),
        (115.342, 5.868, 1.49782),
        (1458.395, 0.1, None),  # 5
        (111.883, 5.83, 1.49782),
        (1458.395, d7, None),
        (-4213.036, 2.473, 1.84666),
        (-133.478, 2.0, 1.72916),
        (59.984, 1.578, None),  # 10
        (128.93, 4.222, 1.84666),
        (-77.994, 2.0, 1.72916),
        (77.642, 4.034, None),
        (-57.953, 2.0, 1.788),
        (-3369.986, d15, None),  # 15
        (130.165, 6.0, 1.72916),
        (-68.142, 0.2, None),
        (284.742, 4.725, 1.51823),
        (-50.235, 2.0, 1.95),
        (-241.532, d20, None),  # 20
        (-56.158, 2.0, 1.883),
        (-110.578, d22, None),
        (INF, 2.0, None),
        (59.819, 2.0, 1.834),
        (40.409, 7.114, 1.5168),  # 25
        (-91.984, 0.1, None),
        (90.161, 2.573, 1.49782),
        (904.396, d28, None),
        (110.032, 2.314, 1.80518),
        (-108.778, 1.5, 1.883),  # 30
        (55.519, 22.382, None),
        (58.247, 1.5, 1.883),
        (30.631, 4.891, 1.60342),
        (598.923, 5.81, None),
        (-34.467, 1.5, 1.883),  # 35
        (-68.483, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9091841B2/example-3")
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
