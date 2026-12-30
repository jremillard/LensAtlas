"""Zoom lens, 7 elements, 39.3 to 77.2 mm, f/4.7 to 6.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d10, d12, d14
    1: (2.06, 14.97, 0.9, 5.25, 7.484596),
    2: (2.06, 8.45, 0.9, 5.25, 23.16011),
    3: (2.06, 3.8, 0.9, 5.25, 45.08886),
    4: (1.62, 3.8, 0.5, 7.48, 40.49254),
}


def rows(d4, d8, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (18.64, 2.6, 1.713),  # 1
        (86.48, 1.5, None),
        (-23.83, 1.0, 1.834),
        (34.25, d4, None),
        (-140.86, 5.3, 1.5796),  # 5
        (-18.83, 0.2, None),
        (37.73, 2.6, 1.5182),
        (-37.73, d8, None),
        (-148.67, 3.1, 1.5317),
        (-20.0, d10, None),  # 10
        (-31.4, 1.3, 1.7725),
        (318.05, d12, None),
        (-13.34, 1.6, 1.7292),
        (-31.0, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5406344A/embodiment-1")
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
