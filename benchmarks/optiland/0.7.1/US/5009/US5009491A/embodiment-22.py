"""Zoom lens, 11 elements, 9.76 to 28 mm, f/0.97 to 1.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (30.413, 2.0, 0.8178156),
    2: (15.391, 9.922, 0.8175895),
    3: (2.4, 29.574, 0.8175569),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-3130.772, 1.2, 1.7725),  # 1
        (49.482, 1.7, None),
        (-88.511, 1.3, 1.7725),
        (26.144, 2.9, 1.84666),
        (118.108, d5, None),  # 5
        (128.44, 2.55, 1.7725),
        (-59.566, 0.1, None),
        (34.041, 1.2, 1.84666),
        (15.334, 5.45, 1.7725),
        (-748.738, d10, None),  # 10
        (INF, 1.5, None),
        (10.871, 5.0, 1.7725),
        (11.372, 2.8, None),
        (-31.419, 1.5, 1.7552),
        (10.211, 2.4, None),  # 15
        (-2193.223, 2.15, 1.7725),
        (-16.893, 0.1, None),
        (14.766, 3.2, 1.7725),
        (-31.967, 3.0, None),
        (INF, 4.8, 1.56883),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-22")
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
