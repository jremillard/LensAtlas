"""Zoom lens, 14 elements, 30 to 107.09 mm, f/4.14 to 5.75. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d25
    1: (2.0, 9.6402, 16.8184),
    2: (20.3065, 5.2156, 22.2346),
    3: (25.6415, 1.8304, 29.9867),
}


def rows(d5, d12, d25):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (346.7451, 0.95, 1.834),  # 1
        (54.0425, 3.0, 1.49782),
        (-63.5775, 4.1293, None),
        (36.4849, 2.35, 1.49782),
        (474.1283, d5, None),  # 5
        (-81.0984, 0.8, 1.6968),
        (35.2884, 0.85, None),
        (-45.4861, 0.8, 1.6968),
        (15.4621, 2.2, 1.84666),
        (242.873, 0.95, None),  # 10
        (-19.8007, 0.8, 1.72916),
        (405.4435, d12, None),
        (INF, 0.5, None),
        (348.1094, 2.15, 1.60311),
        (-21.6711, 0.1, None),  # 15
        (18.4392, 3.3, 1.49782),
        (-15.2984, 0.8, 1.80384),
        (95.0246, 0.1, None),
        (14.4846, 2.7, 1.603),
        (-68.6868, 8.55, None),  # 20
        (-28.4844, 0.8, 1.74399),
        (6.8364, 3.75, 1.61293),
        (-14.9063, 0.84, None),
        (-8.3732, 1.15, 1.788),
        (-15.072, d25, None),  # 25
        (INF, 1.0, 1.5168),
        (INF, 1.5, None),
        (INF, 1.87, 1.5168),
        (INF, 0.4, None),
        (INF, 0.7, 1.5168),  # 30
        (INF, 0.5, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8807854B2/embodiment-2")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
