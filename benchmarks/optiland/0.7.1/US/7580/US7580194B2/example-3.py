"""Zoom projection lens, 9 elements, 20.36 to 24.39 mm, f/2.6 to 2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19, d22
    1: (11.21369, 22.67, 0.0686552),
    2: (3.715894, 25.6951, 0.06186808),
}


def rows(d8, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (80.25, 3.411, 1.744),  # 1
        (287.724, 0.17, None),
        (52.611, 4.564, 1.5156),
        (15.069, 8.849, None),
        (-83.909, 1.5, 1.5186),  # 5
        (24.937, 4.564, None),
        (25.01, 3.269, 1.6444),
        (50.419, d8, None),
        (63.44, 3.286, 1.6457),
        (-76.309, 0.17, None),  # 10
        (20.649, 3.413, 1.6204),
        (74.946, 7.751, None),
        (INF, 1.069, None),
        (-23.785, 2.57, 1.7552),
        (27.534, 0.758, None),  # 15
        (-270.785, 3.711, 1.6672),
        (-20.648, 0.17, None),
        (31.581, 2.991, 1.6361),
        (-50.572, d19, None),
        (INF, 1.05, 1.5069),  # 20
        (INF, 1.85, None),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US7580194B2/example-3")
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
out["f_1_8"] = focal_length(build(table[0:8]))
out["f_9_19"] = focal_length(build(table[8:19]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
