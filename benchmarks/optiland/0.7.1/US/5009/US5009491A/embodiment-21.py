"""Zoom lens, 11 elements, 10.26 to 29.4 mm, f/0.97 to 1.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.51  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (30.485, 2.0, 0.9987774),
    2: (15.008, 10.228, 0.9989465),
    3: (2.4, 29.437, 0.998767),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (489.893, 1.2, 1.7725),  # 1
        (62.201, 1.51, None),
        (-85.507, 1.3, 1.7725),
        (23.453, 2.95, 1.84666),
        (73.005, d5, None),  # 5
        (138.167, 2.65, 1.7725),
        (-58.835, 0.1, None),
        (34.214, 1.2, 1.84666),
        (15.614, 5.6, 1.7725),
        (-557.653, d10, None),  # 10
        (INF, 1.5, None),
        (11.178, 5.2, 1.7725),
        (11.4, 2.9, None),
        (-31.463, 1.6, 1.7552),
        (10.153, 2.5, None),  # 15
        (INF, 2.15, 1.7725),
        (-17.64, 0.1, None),
        (15.164, 3.3, 1.7725),
        (-28.822, 2.9, None),
        (INF, 4.9, 1.56883),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-21")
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
