"""Zoom projection lens, 12 elements, 159.81 to 319.62 mm, f/4.4 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21, d22, d24
    1: (7.76, 68.28, 0.0, 201.5, 15.06003),
    2: (15.16, 41.42, 19.46, 201.5, 15.05365),
    3: (21.51, 11.18, 43.35, 201.5, 15.07726),
}


def rows(d5, d10, d21, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (90.117, 4.1, 1.80518),  # 1
        (56.547, 14.32, 1.62299),
        (376.107, 0.2, None),
        (131.232, 7.5, 1.60311),
        (5907.166, d5, None),  # 5
        (-266.996, 2.5, 1.51742),
        (48.093, 12.2, None),
        (-114.06, 2.3, 1.65844),
        (45.038, 8.46, 1.80518),
        (258.949, d10, None),  # 10
        (INF, 1.0, None),
        (151.424, 9.11, 1.713),
        (-85.221, 0.93, None),
        (-72.101, 2.95, 1.51742),
        (-206.083, 11.81, None),  # 15
        (-117.89, 3.22, 1.69895),
        (148.782, 0.9, None),
        (208.642, 9.21, 1.618),
        (-98.681, 0.2, None),
        (-651.299, 3.98, 1.6968),  # 20
        (-222.928, d21, None),
        (INF, d22, None),
        (140.0, 13.5, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600490A/example-6")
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
