"""Zoom lens, 8 elements, 28.6 to 55 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (24.105, 35.782303),
    2: (10.386, 43.629998),
    3: (1.0, 53.955137),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (35.217, 1.4, 1.66446),  # 1
        (16.083, 6.1, None),
        (-126.956, 1.2, 1.744),
        (31.519, 1.1, None),
        (25.352, 3.2, 1.70055),  # 5
        (3113.422, d6, None),
        (INF, 1.0, None),
        (32.814, 2.4, 1.6968),
        (567.46, 0.15, None),
        (15.006, 3.5, 1.60311),  # 10
        (178.383, 2.3, None),
        (-98.916, 4.0, 1.8075),
        (13.055, 2.0, None),
        (36.512, 2.5, 1.60311),
        (-20.0, 1.0, 1.6398),  # 15
        (-31.144, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969881A/embodiment-1")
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
