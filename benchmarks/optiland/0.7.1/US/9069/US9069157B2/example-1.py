"""Projection zoom lens, 14 elements, 1 to 1.945 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9, d11, d16, d28
    1: (0.0592, 0.0941, 1.0453, 0.0435, 0.0004654451),
    2: (0.5055, 0.0973, 0.5462, 0.0931, 0.0004933149),
    3: (1.0764, 0.1201, 0.0227, 0.0228, 0.0006624092),
}


def rows(d5, d9, d11, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (3.1672, 0.0483, 1.8061),  # 1
        (1.158, 0.1835, 1.60311),
        (9.1711, 0.0047, None),
        (1.2095, 0.168, 1.48749),
        (3.1021, d5, None),  # 5
        (26.8017, 0.0389, 1.7432),
        (1.0484, 0.0652, None),
        (-10.9389, 0.0561, 1.56732),
        (0.8682, d9, None),
        (1.0919, 0.0844, 1.7552),  # 10
        (8.4388, d11, None),
        (1.1362, 0.0525, 1.72825),
        (0.8125, 0.0908, 1.48749),
        (-4.3691, 0.0047, None),
        (2.1082, 0.0634, 1.48749),  # 15
        (-2.5546, d16, None),
        (0.5143, 0.0803, 1.48749),
        (1.6467, 0.0331, None),
        (6.2902, 0.0701, 1.72),
        (1.0603, 0.0138, None),  # 20
        (0.3937, 0.1184, 1.69895),
        (0.2937, 0.0716, None),
        (1.3748, 0.0389, 1.80518),
        (0.4877, 0.1265, None),
        (0.7071, 0.0701, 1.713),  # 25
        (INF, 0.6821, None),
        (INF, 0.0467, 1.50847),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069157B2/example-1")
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
