"""Projection lens, 18 elements, 10 to 16.4 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.5  # no value depends on it

POSITIONS = {  # d11, d15, d21, d39
    1: (29.0713, 4.2253, 2.588, 0.002204),
    2: (20.5109, 0.9012, 14.4725, 0.004257),
    3: (8.4379, 0.3626, 27.0842, 0.004789),
}


def rows(d11, d15, d21, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (36.6835, 4.148, 1.51633),  # 1
        (554.8811, 0.1296, None),
        (30.6404, 1.0885, 1.7725),
        (16.4348, 4.6744, None),
        (-82.0371, 0.933, 1.618),  # 5
        (16.8029, 4.3045, None),
        (-35.5268, 0.7256, 1.713),
        (55.4508, 1.4132, None),
        (40.3543, 0.792, 1.80518),
        (22.1112, 5.7069, 1.7859),  # 10
        (-29.109, d11, None),
        (-14.2649, 0.8034, 1.7725),
        (-74.5529, 0.7234, None),
        (-40.2855, 3.6185, 1.60342),
        (-14.8838, d15, None),  # 15
        (-325.3959, 3.8751, 1.497),
        (-20.6531, 0.2041, None),
        (-23.0649, 0.8734, 1.80518),
        (-50.0925, 0.1294, None),
        (63.5801, 2.1786, 1.6968),  # 20
        (-70.4492, d21, None),
        (INF, 0.1739, None),
        (-39.1251, 0.5183, 1.48749),
        (23.1781, 6.4538, None),
        (35.1193, 1.6228, 1.71736),  # 25
        (-65.8813, 14.4119, None),
        (24.4471, 0.6479, 1.7725),
        (17.5037, 0.9646, None),
        (39.4913, 2.3103, 1.497),
        (-27.1504, 1.3214, None),  # 30
        (-19.0473, 0.508, 1.8061),
        (28.8819, 0.3361, None),
        (41.89, 2.8543, 1.497),
        (-27.7179, 0.0778, None),
        (27.9946, 3.9187, 1.497),  # 35
        (-20.6709, 5.6825, None),
        (INF, 30.192, 1.51633),
        (INF, 0.7775, 1.50847),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8976455B2/example-14")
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
