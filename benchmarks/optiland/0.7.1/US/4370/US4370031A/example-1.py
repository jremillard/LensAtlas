"""Zoom lens, 8 elements, 100 to 173.85 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (89.98, 103.921298),
    2: (29.44, 125.824744),
    3: (1.58, 143.348687),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (106.447, 5.13, 1.72342),  # 1
        (59.204, 24.44, None),
        (-275.618, 4.36, 1.51633),
        (258.402, 1.92, None),
        (92.544, 8.72, 1.7552),  # 5
        (176.241, d6, None),
        (127.664, 7.07, 1.6968),
        (-1858.91, 0.26, None),
        (61.033, 8.45, 1.6968),
        (189.998, 5.9, None),  # 10
        (74.301, 8.13, 1.60311),
        (115.788, 2.55, None),
        (1619.31, 6.71, 1.80518),
        (43.638, 15.98, None),
        (269.518, 7.07, 1.63636),  # 15
        (-122.982, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4370031A/example-1")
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
