"""Reproduction lens, 8 elements, 143 to 134.1 mm, f/10.8 to 10.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d16
    1: (2.3, 8.56, 40.0, 2.990288),
    2: (7.6, 8.38, 34.9, 3.029379),
}


def rows(d4, d7, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (19.07, 3.16, 1.6057),  # 1
        (-143.75, 1.99, 1.85),
        (21.45, 1.3, None),
        (INF, d4, None),
        (22.14, 5.44, 1.5182),  # 5
        (-26.76, 2.5, 1.8467),
        (-51.25, d7, None),
        (30.54, 5.37, 1.5927),
        (-19.22, 3.6, 1.85),
        (37.23, 23.48, None),  # 10
        (-15.99, 2.59, 1.7725),
        (-65.13, 7.57, None),
        (174.4, 6.84, 1.6734),
        (-71.12, d14, None),
        (INF, 3.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5731911A/embodiment-4")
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
