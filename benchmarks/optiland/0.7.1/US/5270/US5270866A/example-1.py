"""Zoom lens, 9 elements, 100 to 188.9 mm, f/3.6 to 5.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d18
    1: (48.87, 36.71, 23.52747),
    2: (26.65, 21.12, 61.321223),
    3: (2.21, 19.15, 87.724665),
}


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (564.61, 4.72, 1.744),  # 1
        (53.18, 6.22, None),
        (56.79, 11.82, 1.72825),
        (111.01, d4, None),
        (61.69, 11.74, 1.60311),  # 5
        (-670.44, 0.42, None),
        (43.08, 9.96, 1.51633),
        (272.08, 2.51, None),
        (-172.38, 11.51, 1.80518),
        (42.99, 3.14, None),  # 10
        (125.38, 7.7, 1.72825),
        (-89.25, d12, None),
        (-89.16, 12.35, 1.5927),
        (-53.44, 6.75, None),
        (-49.55, 3.61, 1.60311),  # 15
        (-84.89, 6.46, None),
        (-49.4, 4.17, 1.60311),
        (-98.91, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-1")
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
