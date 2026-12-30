"""Zoom lens, 15 elements, 1 to 6.41 mm, f/1.4 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d28
    1: (0.139, 1.569, 0.297, 1.182, 0.9711878),
    2: (2.152, 1.086, 1.526, 0.436, 0.9737736),
    3: (2.596, 0.114, 2.842, 0.091, 0.9822619),
}


def rows(d5, d10, d14, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (9.503, 0.18, 1.80518),  # 1
        (3.898, 1.0, 1.51633),
        (-8.368, 0.01, None),
        (3.594, 0.45, 1.6968),
        (6.631, d5, None),  # 5
        (13.096, 0.09, 1.7725),
        (1.366, 0.34, None),
        (-2.808, 0.09, 1.7725),
        (1.396, 0.36, 1.84666),
        (-7.638, d10, None),  # 10
        (2.34, 0.55, 1.7725),
        (-1.606, 0.09, 1.84666),
        (-13.579, 0.09, None),
        (INF, d14, None),
        (-1.79, 0.09, 1.7725),  # 15
        (29.506, d16, None),
        (15.695, 0.36, 1.6968),
        (-2.547, 0.01, None),
        (2.956, 0.36, 1.6968),
        (-33.467, 0.01, None),  # 20
        (2.159, 0.32, 1.6968),
        (5.737, 0.31, None),
        (-2.844, 0.09, 1.80518),
        (2.891, 0.18, None),
        (20.02, 0.36, 1.51633),  # 25
        (-5.733, 0.01, None),
        (2.588, 0.36, 1.51633),
        (-2.716, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4696553A/table-4")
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
