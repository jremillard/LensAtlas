"""Zoom lens, 8 elements, 39.16 to 104.74 mm, f/4.13 to 8.26. Optiland 0.7.1.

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
    1: (21.83, 12.46, 19.628988),
    2: (14.53, 11.08, 27.341784),
    3: (0.8, 6.64, 66.496773),
}


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-141.207, 1.35, 1.7859),  # 1
        (21.077, 2.53, None),
        (24.944, 3.2, 1.80518),
        (76.172, d4, None),
        (44.548, 2.7, 1.48749),  # 5
        (-44.548, 0.15, None),
        (16.7, 4.8, 1.48749),
        (76.076, 0.77, None),
        (-59.744, 5.86, 1.84666),
        (19.546, 0.44, None),  # 10
        (31.964, 3.46, 1.69895),
        (-31.964, d12, None),
        (-32.895, 2.5, 1.74077),
        (-21.063, 5.91, None),
        (-16.85, 1.2, 1.713),  # 15
        (-71.379, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5574599A/example-1")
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
