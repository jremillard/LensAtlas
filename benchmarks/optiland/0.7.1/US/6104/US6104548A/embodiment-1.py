"""Zoom lens, 9 elements, 1 to 2.99 mm, f/2.49 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d8, d9, d17, d19
    1: (0.24, 1.93, 1.93, 0.71, 0.701568),
    2: (1.8, 0.36, 0.88, 1.77, 0.6962385),
    3: (1.79, 0.38, 0.33, 2.31, 0.7023122),
}


def rows(d2, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (5.935, 0.72, 1.51633),  # 1
        (114.032, d2, None),
        (3.497, 0.24, 1.7725),
        (1.147, 0.58, None),
        (-4.799, 0.19, 1.804),  # 5
        (2.491, 0.25, None),
        (2.433, 0.53, 1.69895),
        (-51.97, d8, None),
        (INF, d9, None),
        (6.674, 0.33, 1.83481),  # 10
        (-6.674, 0.04, None),
        (1.54, 0.58, 1.72),
        (6.308, 0.07, None),
        (-7.12, 0.33, 1.84666),
        (1.423, 0.12, None),  # 15
        (5.516, 0.62, 1.804),
        (-2.394, d17, None),
        (INF, 1.19, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6104548A/embodiment-1")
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
out["fg1"] = focal_length(build(table[0:2]))
out["fg2"] = focal_length(build(table[2:8]))
out["fg3"] = focal_length(build(table[9:17]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
