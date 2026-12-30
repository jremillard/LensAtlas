"""Zoom lens, 20 elements, 82.5 to 196 mm, f/2.87 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 29
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d17, d22, d37
    1: (1.89479, 23.9119, 15.92573, 45.95075),
    2: (36.06282, 2.5425, 3.1271, 45.95063),
}


def rows(d7, d17, d22, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (111.7728, 3.0, 1.86074),  # 1
        (81.9056, 10.0, 1.49782),
        (-1122.489, 0.5, None),
        (147.0487, 5.0, 1.49782),
        (1289.3781, 0.5, None),  # 5
        (139.6213, 4.0, 1.49782),
        (308.5193, d7, None),
        (-2307.0854, 3.0, 1.86074),
        (-140.1693, 2.4, 1.84042),
        (185.0435, 1.25, None),  # 10
        (5934.348, 1.5, 1.6172),
        (77.4974, 17.0767, None),
        (-112.4835, 1.5, 1.5186),
        (41.0222, 4.7, 1.80458),
        (140.1085, 2.9, None),  # 15
        (-113.1904, 1.5, 1.717),
        (125.8795, d17, None),
        (313.7972, 4.8, 1.51835),
        (-80.4956, 0.2, None),
        (123.7231, 7.8, 1.56384),  # 20
        (-49.838, 1.6, 1.75692),
        (-228.8136, d22, None),
        (287.3354, 4.0, 1.49782),
        (-187.8453, 1.6, None),
        (-78.3727, 2.5, 1.84666),  # 25
        (-86.2338, 1.3128, None),
        (44.7702, 5.9358, 1.49782),
        (104.2686, 2.2429, None),
        (INF, 0.2, None),
        (29.6647, 4.5096, 1.50137),  # 30
        (49.5802, 0.5701, None),
        (55.4366, 3.5138, 1.80384),
        (27.7231, 20.4617, None),
        (173.6793, 7.8581, 1.60342),
        (-104.7584, 14.6083, None),  # 35
        (-35.2421, 3.1161, 1.78797),
        (-55.9019, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477297A/embodiment-1")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
