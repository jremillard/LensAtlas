"""Zoom lens, 13 elements, 71 to 149.16 mm, f/4. Optiland 0.7.1.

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
    1: (1.48, 31.25, 8.88, 36.947285),
    2: (21.02, 17.56, 3.02, 36.951948),
    3: (32.16, 1.16, 8.28, 36.961322),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (97.98, 2.4, 1.80518),  # 1
        (57.81, 7.03, 1.60311),
        (-1549.25, 0.15, None),
        (116.1, 3.5, 1.51633),
        (3437.5, d5, None),  # 5
        (-329.59, 1.5, 1.72),
        (45.94, 4.62, None),
        (-51.74, 1.5, 1.63854),
        (48.68, 3.3, 1.80518),
        (-380.86, d10, None),  # 10
        (140.44, 5.1, 1.50137),
        (-33.42, 1.5, 1.80518),
        (-54.65, d13, None),
        (30.35, 4.0, 1.49831),
        (99.94, 0.15, None),  # 15
        (34.13, 2.6, 1.49831),
        (70.93, 0.79, None),
        (156.07, 1.6, 1.80518),
        (67.3, 37.93, None),
        (-16.63, 1.6, 1.66672),  # 20
        (-37.23, 0.15, None),
        (96.41, 3.3, 1.59551),
        (-103.32, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4456341A/example-3")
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
