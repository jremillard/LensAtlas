"""Zoom lens, 13 elements, 71.27 to 149.72 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d23
    1: (2.16, 25.58, 35.937477),
    2: (21.53, 14.39, 35.945134),
    3: (32.57, 1.0, 35.945204),
}


def rows(d5, d10, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (109.98, 2.4, 1.80518),  # 1
        (61.22, 7.03, 1.60311),
        (-640.17, 0.15, None),
        (101.81, 3.5, 1.51633),
        (2429.94, d5, None),  # 5
        (-230.5, 1.5, 1.72),
        (42.73, 4.29, None),
        (-52.59, 1.5, 1.63854),
        (41.39, 3.3, 1.80518),
        (-990.2, d10, None),  # 10
        (103.62, 5.1, 1.50137),
        (-33.16, 1.5, 1.80518),
        (-55.14, 1.59, None),
        (31.44, 4.0, 1.49831),
        (150.8, 0.15, None),  # 15
        (35.76, 2.6, 1.49831),
        (76.09, 1.38, None),
        (302.74, 1.6, 1.80518),
        (78.4, 38.91, None),
        (-16.54, 1.6, 1.66672),  # 20
        (-36.96, 0.15, None),
        (81.47, 3.3, 1.59551),
        (-103.55, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4456341A/example-8")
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
