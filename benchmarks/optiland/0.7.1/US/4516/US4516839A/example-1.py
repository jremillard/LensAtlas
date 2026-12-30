"""Zoom lens, 12 elements, 28.7 to 83 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d7, d12, d17, d20
    1: (59.086, 3.0, 9.322, 38.073452),
    2: (22.095, 5.763, 6.559, 49.637),
    3: (1.0, 10.823, 1.499, 62.893899),
}


def rows(d7, d12, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-1346.691, 4.0, 1.5168),  # 1
        (-175.382, 0.15, None),
        (518.632, 2.5, 1.80741),
        (28.654, 8.6, None),
        (193.102, 2.1, 1.5168),  # 5
        (27.382, 7.1, 1.80518),
        (78.34, d7, None),
        (39.131, 1.5, 1.80518),
        (20.79, 7.5, 1.67),
        (-76.684, 0.15, None),  # 10
        (30.675, 4.0, 1.67),
        (100.011, d12, None),
        (-183.42, 3.0, 1.7552),
        (-38.057, 1.3, 1.6968),
        (57.414, 1.8, None),  # 15
        (-410.268, 1.3, 1.60311),
        (69.57, d17, None),
        (188.113, 1.2, 1.807),
        (15.601, 6.0, 1.6),
        (-43.142, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4516839A/example-1")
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
