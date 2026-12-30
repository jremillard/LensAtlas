"""Zoom lens, 16 elements, 51.6 to 195 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d28
    1: (0.553, 44.338, 2.0, 62.873823),
    2: (16.556, 21.373, 10.061, 77.73276),
    3: (35.343, 1.125, 45.212, 62.925513),
}


def rows(d5, d13, d23, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (325.87, 2.8, 1.70154),  # 1
        (66.65, 8.0, 1.43387),
        (-88.76, 0.1, None),
        (55.3, 4.8, 1.48749),
        (220.49, d5, None),  # 5
        (128.9, 1.5, 1.804),
        (33.31, 8.72, None),
        (-31.98, 1.5, 1.7725),
        (-3796.77, 0.07, None),
        (164.63, 3.7, 1.84666),  # 10
        (-56.34, 0.59, None),
        (-43.48, 1.5, 1.618),
        (-91.49, d13, None),
        (136.24, 3.2, 1.60311),
        (-148.64, 0.1, None),  # 15
        (62.5, 3.5, 1.6516),
        (406.19, 0.1, None),
        (38.27, 6.9, 1.48749),
        (-72.18, 6.71, 1.69895),
        (19.53, 6.43, 1.84666),  # 20
        (27.06, 8.5, None),
        (-148.35, 3.0, 1.7352),
        (-54.48, d23, None),
        (92.62, 1.5, 1.744),
        (25.57, 5.0, 1.56384),  # 25
        (150.85, 0.08, None),
        (37.91, 3.0, 1.6968),
        (55.36, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4695133A/example-3")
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
