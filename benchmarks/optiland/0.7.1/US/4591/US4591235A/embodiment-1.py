"""Zoom lens, 13 elements, 28.8 to 82.5 mm, f/3.6 to 4.63. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14, d17, d23
    1: (41.48, 4.2, 18.85, 38.767205),
    2: (14.19, 11.57, 11.49, 46.132294),
    3: (0.8, 21.55, 1.5, 56.126262),
}


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (333.333, 1.7, 1.7725),  # 1
        (37.379, 6.0, None),
        (374.702, 5.0, 1.80741),
        (-68.96, 0.12, None),
        (-175.441, 1.6, 1.7725),  # 5
        (35.419, 1.8, None),
        (30.978, 2.7, 1.84666),
        (42.047, d8, None),
        (36.673, 1.1, 1.834),
        (18.006, 7.8, 1.6968),  # 10
        (-35.528, 1.1, 1.75),
        (-104.959, 0.12, None),
        (31.099, 2.6, 1.618),
        (88.117, d14, None),
        (-102.718, 2.2, 1.80518),  # 15
        (-26.126, 1.0, 1.7425),
        (37.626, d17, None),
        (116.519, 5.0, 1.6405),
        (-31.574, 0.12, None),
        (134.73, 3.2, 1.67),  # 20
        (-64.837, 2.0, None),
        (-27.714, 1.4, 1.7569),
        (-831.721, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4591235A/embodiment-1")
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
