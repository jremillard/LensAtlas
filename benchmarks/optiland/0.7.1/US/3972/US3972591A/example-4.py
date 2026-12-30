"""Zoom lens, 21 elements, 7.239 to 68.83 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.36  # no value depends on it

POSITIONS = {  # d8, d13, d19, d38
    1: (1.339, 69.98, 2.056, 9.321984),
    2: (15.165, 48.967, 9.243, 9.321916),
    3: (28.991, 13.874, 30.51, 9.321832),
}


def rows(d8, d13, d19, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (-452.18, 1.7, 1.80518),  # 1
        (91.642, 1.13, None),
        (95.327, 6.5, 1.713),
        (-169.32, 0.2, None),
        (182.65, 4.0, 1.60311),  # 5
        (-230.35, 0.2, None),
        (40.571, 5.2, 1.60311),
        (93.8515, d8, None),
        (101.06, 0.7, 1.713),
        (20.514, 5.5, None),  # 10
        (-31.549, 0.7, 1.6968),
        (18.838, 3.5, 1.80518),
        (50.9964, d13, None),
        (130.16, 1.0, 1.80518),
        (48.981, 1.34, None),  # 15
        (57.122, 6.0, 1.64),
        (-40.845, 0.2, None),
        (38.987, 2.5, 1.6516),
        (109.837, d19, None),
        (-81.113, 0.7, 1.6516),  # 20
        (22.079, 2.3, 1.80518),
        (42.8213, 2.35, None),
        (INF, 11.0, 1.63854),
        (INF, 5.5, None),
        (21.7, 3.15, 1.757),  # 25
        (65.65, 0.1, None),
        (11.5, 3.88, 1.713),
        (36.0, 1.59, 1.80518),
        (8.13, 6.29, None),
        (-13.8, 1.72, 1.7847),  # 30
        (49.46, 3.9, 1.6779),
        (-18.66, 1.76, None),
        (137.39, 2.36, 1.66446),
        (-31.92, 0.1, None),
        (21.42, 1.8, 1.5927),  # 35
        (1049.52, 1.2, None),
        (INF, 6.8, 1.63854),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3972591A/example-4")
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
out["f_a"] = focal_length(build(table[0:8]))
out["f_b"] = focal_length(build(table[8:13]))
out["f_c"] = focal_length(build(table[13:19]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
