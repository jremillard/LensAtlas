"""Zoom lens, 15 elements, 1 to 19.7 mm, f/1.65 to 2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14, d20, d23, d31
    1: (0.22, 7.28, 0.5, 2.68, 1.461094),
    2: (5.4, 2.11, 2.22, 0.96, 1.438651),
    3: (6.86, 0.65, 1.12, 2.06, 1.432849),
}


def rows(d6, d14, d20, d23, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (15.257, 0.3, 1.846659),  # 1
        (7.634, 0.36, None),
        (10.87, 0.99, 1.603112),
        (-84.464, 0.05, None),
        (6.156, 1.33, 1.603112),  # 5
        (95.517, d6, None),
        (22.162, 0.15, 1.882997),
        (1.597, 0.5, None),
        (-4.863, 0.15, 1.834),
        (4.907, 0.27, None),  # 10
        (3.799, 0.62, 1.846659),
        (-4.675, 0.03, None),
        (-3.804, 0.17, 1.785896),
        (217.759, d14, None),
        (INF, 0.42, None),  # 15
        (53.443, 0.85, 1.583126),
        (-4.258, 0.05, None),
        (5.595, 1.05, 1.719995),
        (-2.961, 0.25, 1.846659),
        (-12.916, d20, None),  # 20
        (-4.385, 0.17, 1.603112),
        (1.992, 0.49, 1.846659),
        (3.225, d23, None),
        (9.664, 0.75, 1.583126),
        (-4.531, 0.05, None),  # 25
        (3.53, 0.17, 1.846659),
        (1.79, 0.03, None),
        (1.812, 1.06, 1.51633),
        (-18.764, 0.49, None),
        (INF, 1.07, 1.51633),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094312A/lens-table-4")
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
