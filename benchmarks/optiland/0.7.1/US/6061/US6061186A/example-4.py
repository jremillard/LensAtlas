"""Zoom lens, 19 elements, 28.71 to 266.69 mm, f/4.22 to 5.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d23, d29, d36
    1: (1.0, 29.94, 18.95, 1.09, 41.825562),
    2: (37.75, 13.58, 10.0, 4.77, 63.856361),
    3: (64.99, 0.29, 10.26, 1.02, 74.060222),
}


def rows(d6, d14, d23, d29, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (167.6, 2.5, 1.84665),  # 1
        (88.56, 0.35, None),
        (93.13, 9.8, 1.49699),
        (-299.27, 0.12, None),
        (64.35, 5.8, 1.69679),  # 5
        (162.66, d6, None),
        (52.5, 1.8, 1.77249),
        (17.01, 8.76, None),
        (-43.28, 1.4, 1.804),
        (40.35, 0.15, None),  # 10
        (30.33, 5.2, 1.84665),
        (-47.31, 1.54, None),
        (-27.93, 1.4, 1.88299),
        (-236.32, d14, None),
        (INF, 1.0, None),  # 15
        (75.11, 2.4, 1.51633),
        (-92.52, 0.2, None),
        (45.75, 3.8, 1.51453),
        (-26.04, 1.3, 1.834),
        (-59.42, 0.2, None),  # 20
        (19.34, 3.3, 1.51453),
        (80.34, 1.2, 1.834),
        (20.11, d23, None),
        (730.48, 4.7, 1.60342),
        (-23.22, 1.65, None),  # 25
        (-20.74, 1.8, 1.84665),
        (-45.59, 0.2, None),
        (239.33, 3.6, 1.60311),
        (-48.48, d29, None),
        (47.43, 1.8, 1.69679),  # 30
        (19.4, 3.0, 1.80518),
        (23.09, 3.28, None),
        (150.88, 1.8, 1.84665),
        (71.11, 0.2, None),
        (29.25, 3.5, 1.60311),  # 35
        (57.01, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6061186A/example-4")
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
