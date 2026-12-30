"""Zoom lens, 14 elements, 28.7 to 83 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d17, d23
    1: (49.231, 2.0, 17.664, 38.005116),
    2: (17.761, 8.231, 11.433, 44.234961),
    3: (1.5, 17.164, 2.5, 53.169738),
}


def rows(d7, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 4.0, 1.5168),  # 1
        (-354.222, 0.15, None),
        (154.099, 2.5, 1.8075),
        (32.955, 9.2, None),
        (-378.87, 2.1, 1.5168),  # 5
        (29.449, 6.0, 1.80518),
        (59.444, d7, None),
        (55.928, 1.5, 1.80518),
        (23.99, 6.5, 1.6968),
        (-76.282, 0.15, None),  # 10
        (30.576, 3.5, 1.67),
        (140.085, d12, None),
        (-109.277, 2.5, 1.80518),
        (-33.822, 1.2, 1.6968),
        (55.8, 1.76, None),  # 15
        (298.534, 1.2, 1.6968),
        (65.044, d17, None),
        (50.887, 1.2, 1.8075),
        (19.53, 5.0, 1.60311),
        (-41.041, 0.12, None),  # 20
        (42.397, 4.8, 1.67),
        (-17.303, 1.5, 1.7425),
        (32.693, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4516839A/example-5")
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
