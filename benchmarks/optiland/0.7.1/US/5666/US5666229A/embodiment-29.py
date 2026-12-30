"""Zoom lens, 13 elements, 38.805 to 134.372 mm, f/4 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d18, d23
    1: (2.2273, 10.8513, 3.7674, 7.5349, 16.14405),
    2: (8.041, 4.6265, 6.5729, 4.7295, 35.00037),
    3: (16.1664, 1.2558, 8.7907, 2.5116, 59.21143),
}


def rows(d3, d9, d14, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (102.3695, 1.38, 1.86074),  # 1
        (45.787, 4.4, 1.5186),
        (-60.9915, d3, None),
        (-43.7761, 1.26, 1.80411),
        (19.8936, 0.88, None),  # 5
        (20.8266, 2.76, 1.78472),
        (-242.4147, 1.13, None),
        (-27.4354, 1.26, 1.7481),
        (-166.9688, d9, None),
        (46.891, 1.88, 1.58913),  # 10
        (-69.748, 0.13, None),
        (20.6174, 2.51, 1.58913),
        (-59.5192, 1.26, 1.79504),
        (436.9679, d14, None),
        (INF, 1.88, None),  # 15
        (53.8202, 2.51, 1.51835),
        (-16.8025, 1.26, 1.80518),
        (-44.6622, d18, None),
        (-83.6953, 2.89, 1.80518),
        (-18.0993, 1.26, 1.84042),  # 20
        (-81.1007, 4.63, None),
        (-11.1111, 1.51, 1.77279),
        (-24.8181, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-29")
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
