"""Zoom lens, 9 elements, 1 to 2.36 mm, f/2.09 to 2.91. Optiland 0.7.1.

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
    1: (0.17, 2.03, 1.15, 0.19, 0.4756346),
    2: (1.48, 0.73, 0.76, 0.58, 0.4707138),
    3: (1.95, 0.26, 0.27, 1.07, 0.4687693),
}


def rows(d2, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (17.554, 0.31, 1.51633),  # 1
        (263.217, d2, None),
        (2.789, 0.19, 1.804),
        (1.233, 0.44, None),
        (-42.527, 0.16, 1.804),  # 5
        (1.952, 0.17, None),
        (1.886, 0.41, 1.68893),
        (17.734, d8, None),
        (INF, d9, None),
        (5.212, 0.31, 1.83481),  # 10
        (-5.212, 0.03, None),
        (1.251, 0.45, 1.713),
        (12.044, 0.03, None),
        (-14.574, 0.56, 1.84666),
        (0.93, 0.14, None),  # 15
        (3.101, 0.41, 1.804),
        (-3.1, d17, None),
        (INF, 0.97, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6104548A/embodiment-3")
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
