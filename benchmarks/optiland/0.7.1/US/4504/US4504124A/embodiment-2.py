"""Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d28
    1: (0.69, 14.77, 10.8, 51.104574),
    2: (12.16, 8.45, 6.3, 60.823173),
    3: (20.85, 2.0, 2.23, 73.17945),
}


def rows(d6, d14, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (203.0261, 2.5, 1.80518),  # 1
        (52.9932, 0.5, None),
        (52.9035, 6.8, 1.58875),
        (-140.4751, 0.1, None),
        (37.3707, 5.0, 1.58913),  # 5
        (100.0258, d6, None),
        (200.2647, 1.4, 1.7725),
        (18.688, 2.5, None),
        (26.9624, 3.5, 1.76182),
        (-65.0322, 1.2, 1.7859),  # 10
        (31.8034, 2.5, None),
        (-34.5237, 1.2, 1.6968),
        (16.6973, 3.5, 1.834),
        (83.6591, d14, None),
        (34.4923, 3.5, 1.51633),  # 15
        (-51.951, 0.11, None),
        (38.283, 3.0, 1.58913),
        (-80.4479, 1.0, None),
        (-37.5878, 1.2, 1.7552),
        (155.4431, d20, None),  # 20
        (50.0702, 4.08, 1.72),
        (-62.1239, 3.24, None),
        (-31.927, 1.2, 1.834),
        (44.9892, 2.1, None),
        (-304.0858, 2.5, 1.66672),  # 25
        (-27.609, 0.1, None),
        (131.0817, 2.7, 1.6968),
        (-112.5991, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4504124A/embodiment-2")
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
