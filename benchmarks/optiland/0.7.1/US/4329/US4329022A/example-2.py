"""Zoom lens, 11 elements, 100 to 198 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d22
    1: (144.45, 136.83741),
    2: (61.64, 168.689656),
    3: (4.11, 212.412801),
}


def rows(d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (473.75, 22.06, 1.6668),  # 1
        (-3737.097, 0.4, None),
        (4028.226, 9.92, 1.72342),
        (109.355, 47.54, None),
        (-1378.871, 17.3, 1.60323),  # 5
        (-234.516, 1.21, None),
        (-410.992, 7.78, 1.7725),
        (134.052, 15.18, None),
        (144.407, 22.67, 1.6727),
        (3193.096, d10, None),  # 10
        (213.786, 8.19, 1.51633),
        (1546.169, 0.43, None),
        (113.71, 27.18, 1.51633),
        (1069.274, 0.4, None),
        (89.435, 15.08, 1.51633),  # 15
        (766.573, 13.39, None),
        (-368.048, 18.23, 1.71736),
        (67.323, 13.31, None),
        (-688.911, 8.63, 1.62041),
        (-135.04, 0.4, None),  # 20
        (175.766, 8.63, 1.62374),
        (618.77, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4329022A/example-2")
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
