"""Zoom lens, 18 elements, 10.304 to 97.582 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.52  # no value depends on it

POSITIONS = {  # d6, d13, d14, d21
    1: (0.5, 55.797, 15.245, 2.528),
    2: (40.523, 15.774, 4.749, 13.024),
    3: (53.897, 2.4, 4.829, 12.944),
}


def rows(d6, d13, d14, d21):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (421.79, 3.0, 1.7552),  # 1
        (64.47, 1.8, None),
        (69.282, 10.5, 1.691),
        (-453.14, 0.1, None),
        (64.47, 7.0, 1.691),  # 5
        (339.85, d6, None),
        (113.824, 1.2, 1.713),
        (17.278, 8.0, None),
        (-48.0, 1.0, 1.713),
        (25.664, 3.2, 1.7552),  # 10
        (69.282, 2.0, None),
        (37.585, 3.0, 1.7552),
        (79.431, d13, None),
        (INF, d14, None),
        (1122.0, 2.0, 1.805518),  # 15
        (32.545, 8.0, 1.61272),
        (-57.46, 0.1, None),
        (99.283, 4.2, 1.713),
        (-172.776, 0.1, None),
        (127.721, 4.4, 1.713),  # 20
        (-68.293, d21, None),
        (-29.853, 1.0, 1.713),
        (20.834, 4.5, 1.7618),
        (227.11, 10.7, None),
        (-1729.0, 3.2, 1.691),  # 25
        (-35.737, 4.1, None),
        (112.204, 2.2, 1.80518),
        (32.315, 2.7, None),
        (82.939, 3.3, 1.4645),
        (-35.228, 0.1, None),  # 30
        (97.166, 4.1, 1.60311),
        (-22.386, 1.5, 1.80518),
        (-92.387, 28.53, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4451124A/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_A"] = focal_length(build(table[0:6]))
out["f_B"] = focal_length(build(table[6:13]))
out["f_C"] = focal_length(build(table[14:21]))
out["f_D"] = focal_length(build(table[21:33]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
