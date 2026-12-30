"""Zoom lens, 9 elements, 10.311 to 26.211 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d4, d8, d10, d24
    1: (1.01, 0.82, 13.17, 1.282597),
    2: (7.69, 1.76, 5.55, 1.310777),
    3: (13.2, 0.8, 1.0, 1.287471),
}


def rows(d4, d8, d10, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (23.68, 1.5, 1.84666),  # 1
        (16.863, 0.28, None),
        (18.133, 4.6, 1.72916),
        (INF, d4, None),
        (42.405, 0.9, 1.6968),  # 5
        (9.169, 2.59, None),
        (-14.202, 0.8, 1.617),
        (66.699, d8, None),
        (27.136, 1.7, 1.84666),
        (INF, d10, None),  # 10
        (INF, 1.8, None),
        (30.385, 2.1, 1.7847),
        (-15.233, 0.35, None),
        (-8.619, 4.55, 1.80518),
        (22.832, 0.07, None),  # 15
        (27.008, 3.4, 1.617),
        (-10.322, 0.15, None),
        (56.56, 2.1, 1.60311),
        (-26.448, 13.8, None),
        (INF, 1.6, 1.51633),  # 20
        (INF, 4.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.6, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5168402A/embodiment-3")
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
