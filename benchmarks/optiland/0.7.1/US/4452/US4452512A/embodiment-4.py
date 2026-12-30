"""Zoom lens, 7 elements, 36 to 68 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (36.743, 47.012182),
    2: (0.599, 68.586638),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (43.7155, 2.24, 1.6228),  # 1
        (23.0467, 8.014, None),
        (583.0754, 2.14, 1.6228),
        (37.4587, 4.698, None),
        (32.383, 4.23, 1.6398),  # 5
        (74.6168, d6, None),
        (52.9675, 3.498, 1.691),
        (-127.281, 0.202, None),
        (23.6257, 3.652, 1.641),
        (105.906, 5.191, None),  # 10
        (-81.9425, 2.989, 1.80518),
        (21.7018, 5.257, None),
        (196.271, 4.241, 1.60342),
        (-28.1096, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4452512A/embodiment-4")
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
print(json.dumps(out))
