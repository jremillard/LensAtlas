"""Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d28
    1: (0.63, 15.2, 10.43, 49.64535),
    2: (12.09, 8.02, 6.84, 60.334074),
    3: (20.78, 1.64, 3.39, 73.069022),
}


def rows(d6, d14, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (645.4805, 2.5, 1.7552),  # 1
        (54.0001, 1.5, None),
        (70.5815, 7.8, 1.6935),
        (-414.7811, 0.1, None),
        (42.9212, 5.0, 1.58913),  # 5
        (-1198.55, d6, None),
        (82.7804, 1.5, 1.7725),
        (16.734, 2.3, None),
        (21.1341, 3.5, 1.76182),
        (-209.2856, 1.2, 1.7859),  # 10
        (31.259, 2.5, None),
        (-39.856, 1.2, 1.6935),
        (14.6466, 3.5, 1.834),
        (47.9734, d14, None),
        (28.0985, 4.0, 1.62299),  # 15
        (-64.5269, 0.11, None),
        (79.5342, 3.0, 1.6968),
        (-168.8284, 0.8, None),
        (-32.9358, 1.2, 1.78472),
        (730.1423, d20, None),  # 20
        (41.1027, 3.0, 1.6968),
        (-35.0672, 3.3, None),
        (-21.6397, 1.2, 1.8061),
        (50.4233, 1.9, None),
        (-149.3446, 3.0, 1.6968),  # 25
        (-26.9313, 0.1, None),
        (-253.6552, 2.7, 1.6968),
        (-51.5888, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4504124A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
