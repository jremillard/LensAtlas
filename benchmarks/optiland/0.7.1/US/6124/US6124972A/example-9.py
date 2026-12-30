"""Zoom lens, 15 elements, 76.12 to 291.49 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d23, d26
    1: (4.0, 31.3, 4.0, 23.8, 22.4, 41.502097),
    2: (33.38, 20.57, 14.73, 18.2, 17.35, 52.167598),
    3: (59.0, 2.0, 33.3, 21.6, 3.99, 62.099075),
}


def rows(d5, d10, d16, d18, d23, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (104.82, 2.8, 1.80518),  # 1
        (65.22, 6.6, 1.51633),
        (1064.41, 0.2, None),
        (157.35, 4.6, 1.51633),
        (-339.86, d5, None),  # 5
        (-172.44, 1.5, 1.7725),
        (63.56, 4.9, None),
        (-34.89, 1.5, 1.51633),
        (78.96, 3.5, 1.84666),
        (-270.7, d10, None),  # 10
        (63.23, 4.4, 1.60311),
        (-77.78, 0.2, None),
        (57.33, 4.8, 1.48749),
        (-59.18, 1.5, 1.834),
        (210.5, 3.0, None),  # 15
        (INF, d16, None),
        (-58.16, 2.5, 1.60311),
        (-77.22, d18, None),
        (177.2, 4.2, 1.60311),
        (-42.39, 1.5, 1.80518),  # 20
        (-88.25, 0.2, None),
        (56.85, 2.8, 1.51633),
        (218.49, d23, None),
        (-44.17, 1.5, 1.7725),
        (51.97, 3.3, 1.80518),  # 25
        (2229.01, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124972A/example-9")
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
