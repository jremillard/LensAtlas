"""Zoom lens, 15 elements, 152.93 to 294 mm, f/5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d29
    1: (2.0, 43.17, 91.447567),
    2: (9.58, 26.85, 100.190088),
    3: (17.68, 1.99, 116.961957),
}


def rows(d8, d15, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (132.084, 2.5, 1.71736),  # 1
        (96.856, 0.2, None),
        (98.019, 8.18, 1.497),
        (-375.75, 15.3, None),
        (88.77, 2.3, 1.63636),  # 5
        (63.913, 0.28, None),
        (64.6, 7.64, 1.43875),
        (1213.586, d8, None),
        (-1615.145, 1.7, 1.58313),
        (70.317, 3.77, None),  # 10
        (-127.349, 1.7, 1.60311),
        (63.789, 4.51, 1.80518),
        (-1526.602, 1.41, None),
        (-123.843, 1.7, 1.7725),
        (328.908, d15, None),  # 15
        (INF, 2.0, None),
        (978.53, 2.67, 1.58913),
        (-222.583, 0.1, None),
        (146.126, 5.8, 1.51633),
        (-65.168, 1.7, 1.74077),  # 20
        (-308.069, 0.1, None),
        (39.335, 5.6, 1.497),
        (126.463, 8.33, None),
        (-15245.043, 1.7, 1.80518),
        (352.526, 25.71, None),  # 25
        (138.81, 3.0, 1.80518),
        (-453.633, 16.27, None),
        (-30.309, 2.2, 1.8061),
        (-56.218, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6778329B2/embodiment-3")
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
