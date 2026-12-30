"""Zoom lens, 15 elements, 28.7 to 83 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13, d18, d24
    1: (44.395, 2.0, 11.553, 37.851516),
    2: (15.837, 4.806, 8.747, 50.658604),
    3: (1.0, 10.553, 3.0, 63.406054),
}


def rows(d7, d13, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (233.239, 4.0, 1.75),  # 1
        (-1472.385, 0.15, None),
        (126.859, 2.5, 1.7725),
        (31.104, 8.8, None),
        (-301.349, 2.1, 1.7725),  # 5
        (57.641, 4.5, 1.80518),
        (163.111, d7, None),
        (89.213, 4.7, 1.7725),
        (-41.917, 1.5, 1.75),
        (89.077, 4.5, 1.66892),  # 10
        (-77.829, 0.15, None),
        (25.625, 3.8, 1.67),
        (92.999, d13, None),
        (181.053, 3.0, 1.7552),
        (-38.021, 1.3, 1.6968),  # 15
        (51.03, 1.8, None),
        (-59.807, 1.2, 1.60311),
        (43.492, d18, None),
        (108.383, 1.2, 1.80741),
        (26.485, 4.5, 1.61272),  # 20
        (-33.088, 0.15, None),
        (41.284, 6.0, 1.67),
        (-15.778, 1.5, 1.7425),
        (54.258, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4516839A/example-3")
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
