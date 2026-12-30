"""Zoom lens, 15 elements, 76.5 to 147 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d22, d24, d27
    1: (4.21, 37.61, 16.4, 9.64, 43.49492),
    2: (18.08, 24.16, 15.11, 10.94, 42.96575),
    3: (28.02, 1.19, 2.26, 23.79, 56.07501),
}


def rows(d8, d13, d22, d24, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (112.69, 6.64, 1.74809),  # 1
        (853.82, 0.1, None),
        (100.0, 6.24, 1.49782),
        (452.8, 10.38, None),
        (-1222.5, 3.5, 1.79504),  # 5
        (123.32, 1.0, None),
        (144.17, 5.62, 1.49782),
        (-312.94, d8, None),
        (-442.98, 3.72, 1.86074),
        (-75.83, 2.0, 1.64),  # 10
        (73.35, 5.98, None),
        (-62.76, 2.0, 1.6968),
        (203.9, d13, None),
        (INF, 2.0, None),
        (-302.2, 2.0, 1.80518),  # 15
        (72.83, 7.6, 1.67024),
        (-70.86, 0.1, None),
        (157.84, 3.51, 1.8041),
        (-293.04, 0.1, None),
        (49.28, 11.34, 1.67024),  # 20
        (105.73, 3.97, 1.79504),
        (88.56, d22, None),
        (-1040.7, 3.0, 1.603),
        (43.53, d24, None),
        (168.71, 2.0, 1.79504),  # 25
        (63.56, 5.89, 1.8041),
        (-88.28, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835282A/table-1")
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
