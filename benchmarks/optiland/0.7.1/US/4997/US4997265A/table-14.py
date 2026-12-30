"""Reproduction lens, 6 elements, 168.48 mm, f/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d13
    1: (3.942, 7.622, 8.909, 2.655, 485.2143),
    2: (1.018, 10.546, 10.546, 1.018, 356.1235),
    3: (2.655, 8.909, 7.622, 3.942, 227.0202),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-59.782, 3.309, 1.59551),  # 1
        (1897.085, d2, None),
        (161.802, 12.468, 1.67003),
        (-61.707, d4, None),
        (-42.215, 8.001, 1.78472),  # 5
        (-53.865, 0.503, None),
        (INF, 0.503, None),
        (53.865, 8.001, 1.78472),
        (42.215, d9, None),
        (61.707, 12.468, 1.67003),  # 10
        (-161.802, d11, None),
        (-1897.085, 3.309, 1.59551),
        (59.782, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4997265A/table-14")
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
