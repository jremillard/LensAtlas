"""Zoom lens, 13 elements, 70.96 to 149.07 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d23
    1: (1.76, 25.68, 11.27, 37.183212),
    2: (20.98, 14.64, 3.09, 37.190964),
    3: (32.1, 1.24, 5.38, 37.188964),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (92.29, 2.4, 1.80518),  # 1
        (54.8, 7.03, 1.60311),
        (-1926.63, 0.15, None),
        (110.5, 3.5, 1.51633),
        (2461.28, d5, None),  # 5
        (-224.3, 1.5, 1.72),
        (42.63, 3.62, None),
        (-49.27, 1.5, 1.63854),
        (42.79, 3.3, 1.80518),
        (-468.54, d10, None),  # 10
        (117.14, 5.1, 1.50137),
        (-31.43, 1.5, 1.80518),
        (-51.46, d13, None),
        (30.33, 4.0, 1.49831),
        (146.51, 0.15, None),  # 15
        (36.72, 2.6, 1.49831),
        (74.61, 0.74, None),
        (242.37, 1.6, 1.80518),
        (76.89, 37.73, None),
        (-16.65, 1.6, 1.66672),  # 20
        (-36.67, 0.15, None),
        (99.32, 3.3, 1.59551),
        (-99.32, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4456341A/example-2")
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
