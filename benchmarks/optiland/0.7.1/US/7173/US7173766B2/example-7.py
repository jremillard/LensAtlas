"""Projection zoom lens, 24 to 31 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d16, d25, d30
    1: (3.4616, 10.5437, 2.2131, 1.27, 12.965),
    2: (2.939, 0.4289, 6.917, 7.2171, 12.77),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (54.424, 6.5, 1.8042),  # 1
        (187.65, 0.2, None),
        (36.414, 1.6, 1.7725),
        (22.255, 7.7, None),
        (264.148, 1.5, 1.60311),  # 5
        (23.834, 10.0, None),
        (-37.729, 1.4, 1.497),
        (111.551, d8, None),
        (-1402.124, 5.0, 1.835),
        (-65.737, d10, None),  # 10
        (43.154, 8.4, 1.64769),
        (-29.676, 1.0, 1.80518),
        (-73.408, 18.4, None),
        (49.403, 5.0, 1.4565),
        (-25.516, 1.0, 1.58913),  # 15
        (-39.01, d16, None),
        (-169.873, 2.0, 1.71736),
        (43.217, 5.6, None),
        (-18.026, 1.0, 1.7552),
        (62.357, 8.1, 1.60311),  # 20
        (-24.963, 0.2, None),
        (-149.985, 5.4, 1.7725),
        (-49.888, 0.2, None),
        (68.536, 4.4, 1.60311),
        (INF, d25, None),  # 25
        (44.922, 5.5, 1.75211),
        (222.055, 0.8, None),
        (INF, 25.0, 1.58913),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173766B2/example-7")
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
print(json.dumps(out))
