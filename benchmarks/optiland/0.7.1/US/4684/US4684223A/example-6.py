"""Zoom lens, 13 elements, 29 to 82.1 mm, f/4 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d20, d25
    1: (41.51, 1.187, 36.61539),
    2: (11.229, 7.647, 49.15798),
    3: (0.784, 13.631, 60.7763),
}


def rows(d10, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (131.024, 4.45, 1.60311),  # 1
        (642381.687, 0.12, None),
        (74.19, 1.92, 1.804),
        (21.614, 8.98, None),
        (350.693, 4.54, 1.63636),  # 5
        (-61.719, 0.78, None),
        (-55.671, 1.4, 1.804),
        (89.969, 1.12, None),
        (34.879, 3.01, 1.80518),
        (62.555, d10, None),  # 10
        (44.496, 2.96, 1.713),
        (-1047.465, 0.13, None),
        (25.777, 2.98, 1.7725),
        (50.599, 3.15, None),
        (25.778, 2.67, 1.6968),  # 15
        (54.439, 0.99, None),
        (410.781, 2.25, 1.84666),
        (17.137, 2.18, None),
        (65.163, 5.72, 1.7495),
        (-49.823, d20, None),  # 20
        (-258.095, 1.75, 1.56732),
        (-76.57, 1.07, 1.79952),
        (57.414, 2.7, None),
        (75.198, 2.29, 1.64769),
        (-155.372, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4684223A/example-6")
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
