"""Zoom lens, 14 elements, 51.5 to 195 mm, f/2.95 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d25
    1: (2.883, 50.035, 5.006, 38.86895),
    2: (14.285, 31.496, 2.782, 48.37363),
    3: (23.334, 15.039, 0.994, 57.80664),
    4: (28.899, 1.0, 0.5, 67.12623),
}


def rows(d5, d10, d15, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (101.687, 7.471, 1.487),  # 1
        (-198.419, 0.2, None),
        (95.447, 7.353, 1.487),
        (-139.52, 2.0, 1.805),
        (-5325.16, d5, None),  # 5
        (-190.88, 1.5, 1.773),
        (48.001, 5.742, None),
        (-58.215, 2.0, 1.697),
        (42.255, 4.992, 1.847),
        (2180.742, d10, None),  # 10
        (154.385, 3.104, 1.847),
        (-536.964, 0.2, None),
        (34.221, 8.851, 1.487),
        (-42.312, 1.5, 1.805),
        (124.66, d15, None),  # 15
        (27.114, 5.691, 1.581),
        (167.817, 6.077, None),
        (35.204, 1.5, 1.847),
        (22.92, 1.62, None),
        (36.325, 6.578, 1.541),  # 20
        (-83.5, 8.928, None),
        (-18.143, 1.5, 1.834),
        (114.343, 0.617, None),
        (278.786, 3.152, 1.847),
        (-35.211, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4462664A/table-v")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
