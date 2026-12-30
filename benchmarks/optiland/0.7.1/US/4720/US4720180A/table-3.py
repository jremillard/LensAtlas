"""Zoom lens, 13 elements, 1 to 5.92 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d24
    1: (0.06, 2.14, 0.5, 0.6744795),
    2: (2.19, 0.87, 0.26, 0.9155132),
    3: (3.42, 0.14, 0.62, 0.5568048),
}


def rows(d5, d10, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (13.691, 0.2, 1.80518),  # 1
        (5.081, 1.0, 1.51633),
        (-14.585, 0.01, None),
        (3.876, 0.64, 1.6968),
        (12.945, d5, None),  # 5
        (21.285, 0.1, 1.7725),
        (1.483, 0.37, None),
        (-1.706, 0.1, 1.7725),
        (2.426, 0.27, 1.84666),
        (-5.315, d10, None),  # 10
        (58.698, 0.27, 1.7725),
        (-6.617, 0.01, None),
        (3.194, 0.38, 1.7859),
        (-4.195, 0.09, 1.84666),
        (13.585, 0.09, None),  # 15
        (INF, d16, None),
        (1.382, 0.36, 1.6516),
        (5.021, 0.01, None),
        (0.926, 0.32, 1.60311),
        (2.034, 0.14, None),  # 20
        (4.183, 0.09, 1.84666),
        (0.617, 0.36, None),
        (1.152, 0.36, 1.62004),
        (-7.925, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4720180A/table-3")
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
