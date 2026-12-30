"""Zoom lens, 12 elements, 72.45 to 193 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d21
    1: (1.539, 33.258, 37.242082),
    2: (16.115, 18.682, 51.643262),
    3: (29.697, 5.1, 68.299126),
}


def rows(d3, d8, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (83.619, 2.3, 1.80518),  # 1
        (44.971, 9.0, 1.62374),
        (-328.662, d3, None),
        (212.498, 5.01, 1.7552),
        (-35.776, 1.5, 1.66672),  # 5
        (51.473, 5.44, None),
        (-40.46, 1.3, 1.7725),
        (-586.527, d8, None),
        (108.182, 8.0, 1.67003),
        (-27.48, 1.5, 1.7847),  # 10
        (-94.106, 0.1, None),
        (33.462, 6.51, 1.51633),
        (-154.544, 1.44, None),
        (-139.853, 1.96, 1.7725),
        (477.511, 31.53, None),  # 15
        (242.882, 2.82, 1.69895),
        (-129.338, 6.27, None),
        (-22.322, 1.2, 1.7725),
        (-88.565, 0.1, None),
        (104.48, 4.07, 1.7495),  # 20
        (-417.921, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4836662A/embodiment-6")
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
