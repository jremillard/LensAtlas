"""Zoom lens, 14 elements, 81 to 194.44 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d25
    1: (3.54, 37.346, 12.0, 45.61221),
    2: (25.76, 23.061, 4.065, 45.61234),
    3: (39.84, 1.332, 11.713, 45.61281),
}


def rows(d5, d10, d13, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (299.582, 3.0, 1.80518),  # 1
        (99.34, 6.4, 1.58913),
        (-223.035, 0.1, None),
        (85.752, 4.89, 1.58913),
        (535.718, d5, None),  # 5
        (-303.748, 1.6, 1.713),
        (58.079, 2.97, None),
        (-74.086, 1.6, 1.713),
        (39.082, 4.19, 1.80518),
        (321.421, d10, None),  # 10
        (102.994, 1.6, 1.64769),
        (35.328, 6.44, 1.58913),
        (-129.625, d13, None),
        (38.933, 4.44, 1.51633),
        (196.503, 0.2, None),  # 15
        (50.668, 2.52, 1.51633),
        (88.204, 9.11, None),
        (-649.191, 9.79, 1.74),
        (87.775, 30.01, None),
        (150.725, 3.36, 1.60729),  # 20
        (-65.259, 3.59, None),
        (-26.416, 1.5, 1.6935),
        (223.506, 0.1, None),
        (62.316, 3.97, 1.60729),
        (-144.433, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4094586A/example-2")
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
out["f_a"] = focal_length(build(table[13:19]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
