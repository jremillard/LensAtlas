"""Zoom lens, 13 elements, 12.24 to 39.14 mm, f/2 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.61  # no value depends on it

POSITIONS = {  # d5, d11, d12, d24, d26
    1: (1.38, 17.54, 6.3, 5.0, 4.27),
    2: (9.41, 9.52, 3.96, 7.33, 4.27),
    3: (17.43, 1.49, 1.47, 9.82, 4.27),
}


def rows(d5, d11, d12, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (124.26, 1.5, 1.80518),  # 1
        (49.96, 5.2, 1.51633),
        (-84.17, 0.2, None),
        (28.66, 3.2, 1.60311),
        (64.85, d5, None),  # 5
        (35.98, 1.0, 1.8061),
        (15.08, 3.16, None),
        (-23.81, 1.0, 1.7725),
        (15.58, 1.18, None),
        (18.94, 3.0, 1.84666),  # 10
        (570.7, d11, None),
        (INF, d12, None),
        (36.67, 1.0, 1.7552),
        (19.37, 0.5, None),
        (24.46, 2.5, 1.7725),  # 15
        (-59.11, 0.15, None),
        (11.81, 3.0, 1.7725),
        (59.51, 2.34, None),
        (-221.31, 3.0, 1.80518),
        (9.45, 2.23, None),  # 20
        (-88.3, 2.0, 1.60311),
        (-18.24, 0.15, None),
        (17.36, 2.5, 1.697),
        (54.87, d24, None),
        (INF, 7.3, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4991942A/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
