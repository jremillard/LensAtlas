"""Zoom lens, 15 elements, 76.72 to 291.89 mm. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d16, d21, d27
    1: (3.5, 37.0, 40.6, 9.7, 39.558752),
    2: (28.15, 21.31, 40.85, 8.4, 56.300016),
    3: (58.5, 2.0, 52.2, 2.0, 70.599937),
}


def rows(d5, d10, d16, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (101.63, 2.8, 1.80518),  # 1
        (65.89, 6.8, 1.51633),
        (1548.89, 0.2, None),
        (207.11, 4.2, 1.48749),
        (-337.94, d5, None),  # 5
        (-125.77, 1.5, 1.7725),
        (151.03, 2.8, None),
        (-67.5, 1.5, 1.618),
        (44.49, 3.4, 1.84666),
        (125.21, d10, None),  # 10
        (INF, 1.5, None),
        (157.7, 3.7, 1.48749),
        (-86.24, 0.2, None),
        (46.44, 5.7, 1.60311),
        (-78.17, 1.5, 1.834),  # 15
        (308.7, d16, None),
        (159.74, 4.6, 1.60311),
        (-35.11, 1.5, 1.80518),
        (-118.95, 0.2, None),
        (38.8, 4.0, 1.51633),  # 20
        (2284.84, d21, None),
        (-68.32, 1.5, 1.7725),
        (34.06, 3.6, None),
        (-162.72, 1.5, 1.6968),
        (98.0, 0.2, None),  # 25
        (49.2, 4.3, 1.80518),
        (-185.92, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124972A/example-8")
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
