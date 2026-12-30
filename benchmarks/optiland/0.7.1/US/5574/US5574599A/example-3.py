"""Zoom lens, 8 elements, 39.15 to 104.75 mm, f/4.1 to 8.26. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d16
    1: (20.09, 11.21, 18.914551),
    2: (13.07, 10.43, 25.80819),
    3: (0.8, 5.85, 64.676531),
}


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-159.966, 1.3, 1.7859),  # 1
        (20.336, 2.35, None),
        (23.7, 3.2, 1.80518),
        (64.799, d4, None),
        (24.353, 3.4, 1.48749),  # 5
        (-57.202, 0.15, None),
        (17.397, 2.5, 1.51633),
        (72.203, 0.7, None),
        (-77.604, 5.87, 1.84666),
        (17.779, 0.68, None),  # 10
        (38.717, 5.11, 1.76182),
        (-38.717, d12, None),
        (-37.892, 2.5, 1.62004),
        (-23.128, 7.13, None),
        (-18.594, 1.25, 1.713),  # 15
        (-83.629, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5574599A/example-3")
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
