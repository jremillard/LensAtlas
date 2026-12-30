"""Zoom lens, 19 elements, 150 to 600 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d14, d19, d24, d34
    1: (1.025, 41.72, 114.796, 122.2175),
    2: (99.236, 29.416, 28.889, 122.2234),
    3: (149.045, 4.938, 3.558, 122.2298),
}


def rows(d14, d19, d24, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (342.83, 8.21, 1.48749),  # 1
        (-659.02, 0.2, None),
        (142.563, 8.19, 1.497),
        (379.93, 30.86, None),
        (1244.89, 3.5, 1.7859),  # 5
        (221.79, 6.31, None),
        (506.57, 3.5, 1.7859),
        (184.013, 38.52, None),
        (328.07, 6.86, 1.497),
        (-475.08, 0.2, None),  # 10
        (160.086, 6.15, 1.497),
        (541.485, 2.0, None),
        (514.7, 3.0, 1.5163),
        (281.96, d14, None),
        (-827.66, 1.5, 1.6425),  # 15
        (60.371, 8.09, None),
        (-65.481, 1.5, 1.6425),
        (64.303, 4.28, 1.8051),
        (1404.9, d19, None),
        (527.33, 4.61, 1.6031),  # 20
        (-77.35, 0.2, None),
        (126.845, 5.33, 1.48749),
        (-81.459, 1.5, 1.834),
        (-5600.0, d24, None),
        (160.766, 4.0, 1.48749),  # 25
        (-326.67, 1.0, None),
        (49.852, 6.51, 1.497),
        (-250.05, 2.0, 1.59551),
        (75.885, 43.03, None),
        (-225.6, 1.5, 1.53375),  # 30
        (93.124, 1.84, None),
        (176.451, 1.5, 1.79952),
        (36.268, 4.78, 1.62004),
        (-117.14, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4110006A/example-2")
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
