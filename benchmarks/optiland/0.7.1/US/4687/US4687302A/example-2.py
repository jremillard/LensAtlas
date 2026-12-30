"""Zoom lens, 14 elements, 100 to 192 mm, f/4 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d19, d25, d28
    1: (91.362, 8.972, 2.043, 74.03638),
    2: (28.951, 8.384, 38.877, 74.00918),
    3: (2.378, 5.871, 73.327, 74.08436),
}


def rows(d6, d19, d25, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (164.85, 6.03, 1.834),  # 1
        (68.82, 16.35, None),
        (-458.53, 4.51, 1.49831),
        (274.35, 6.11, None),
        (98.76, 7.11, 1.80518),  # 5
        (207.38, d6, None),
        (106.09, 6.56, 1.72916),
        (805.39, 0.18, None),
        (63.09, 7.09, 1.72916),
        (126.21, 0.21, None),  # 10
        (52.05, 6.01, 1.52542),
        (62.25, 6.95, None),
        (181.12, 5.55, 1.78472),
        (41.63, 9.53, None),
        (INF, 0.96, None),  # 15
        (214.44, 7.42, 1.52542),
        (-250.71, 2.01, None),
        (67.46, 7.63, 1.51821),
        (115.86, d19, None),
        (-1485.62, 7.88, 1.65128),  # 20
        (-74.56, 1.18, None),
        (-79.4, 5.68, 1.6516),
        (48.99, 2.02, None),
        (57.2, 8.58, 1.64),
        (711.14, d25, None),  # 25
        (2170.29, 5.69, 1.60342),
        (90.92, 9.54, 1.62299),
        (-334.02, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4687302A/example-2")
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
out["f_I"] = None  # this program cannot calculate it
out["f_II"] = None  # this program cannot calculate it
out["f_III"] = None  # this program cannot calculate it
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
