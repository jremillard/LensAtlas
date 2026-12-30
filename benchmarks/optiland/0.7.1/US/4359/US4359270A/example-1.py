"""Zoom lens, 12 elements, 35.97 to 132 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d13, d21
    1: (1.47, 34.35, 5.8, 42.258452),
    2: (14.79, 26.72, 3.35, 46.566713),
    3: (28.04, 15.52, 1.08, 55.225405),
    4: (33.34, 10.41, 0.39, 59.892159),
    5: (45.64, 4.34, 1.59, 56.079683),
}


def rows(d5, d11, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (115.0, 1.8, 1.84666),  # 1
        (67.312, 8.2, 1.618),
        (388.0, 0.1, None),
        (75.596, 6.22, 1.67),
        (325.5, d5, None),  # 5
        (1370.0, 1.11, 1.741),
        (20.382, 6.16, None),
        (-108.316, 1.0, 1.64328),
        (49.832, 2.39, None),
        (35.571, 3.28, 1.84666),  # 10
        (126.0, d11, None),
        (104.599, 2.31, 1.7725),
        (-225.0, d13, None),
        (20.5, 8.07, 1.54072),
        (-45.3, 1.21, 1.80518),  # 15
        (60.078, 11.01, None),
        (56.85, 2.1, 1.84666),
        (25.92, 5.63, 1.66446),
        (-28.75, 3.37, None),
        (-16.827, 1.2, 1.883),  # 20
        (-39.006, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4359270A/example-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
