"""Zoom lens, 13 elements, 1 to 5.52 mm, f/1.4 to 1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d26
    1: (0.256, 2.7509, 1.6594, 0.4578, 0.498518),
    2: (1.7018, 1.3051, 0.9502, 1.1671, 0.498474),
    3: (2.4156, 0.5914, 0.1374, 1.9798, 0.498427),
}


def rows(d5, d10, d11, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (15.1717, 0.1928, 1.80518),  # 1
        (5.0971, 0.6506, 1.60311),
        (-10.0692, 0.0181, None),
        (3.2671, 0.3614, 1.62299),
        (6.324, d5, None),  # 5
        (-14.6297, 0.1205, 1.7725),
        (1.9562, 0.346, None),
        (-3.0111, 0.1205, 1.6968),
        (2.0179, 0.4217, 1.84666),
        (104.2199, d10, None),  # 10
        (INF, d11, None),
        (11.7622, 0.3855, 1.713),
        (-3.9049, 0.0181, None),
        (3.8392, 0.5542, 1.6968),
        (-2.9425, 0.1205, 1.84666),  # 15
        (-47.3102, d16, None),
        (-2.2482, 0.1205, 1.60311),
        (36.2018, 0.8447, None),
        (6.7139, 0.5181, 1.6968),
        (-3.3161, 0.0181, None),  # 20
        (2.5036, 0.1205, 1.84666),
        (1.4558, 0.1743, None),
        (2.3658, 0.5181, 1.7725),
        (-11.5514, 0.6024, None),
        (INF, 0.6627, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-3")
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
