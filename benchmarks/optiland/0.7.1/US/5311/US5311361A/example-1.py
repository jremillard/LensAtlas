"""Zoom lens, 11 elements, 36.27 to 68.03 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (1.97, 16.6, 21.04),
    2: (7.28, 8.96, 23.65),
    3: (13.62, 1.2, 24.94),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (36.916, 1.5, 1.80518),  # 1
        (23.954, 6.5, 1.56384),
        (75.072, 0.15, None),
        (23.851, 3.09, 1.5725),
        (39.138, d5, None),  # 5
        (320.73, 1.22, 1.72916),
        (15.548, 2.48, None),
        (35.614, 1.04, 1.7725),
        (17.147, 1.8, None),
        (17.181, 2.99, 1.72825),  # 10
        (41.151, d11, None),
        (INF, 1.0, None),
        (12.391, 2.73, 1.51633),
        (486.828, 0.21, None),
        (44.548, 2.26, 1.51633),  # 15
        (-23.044, 0.89, None),
        (-16.082, 1.0, 1.7847),
        (-43.818, 6.15, None),
        (-155.375, 1.97, 1.54814),
        (-25.088, 4.16, None),  # 20
        (-8.256, 1.17, 1.7725),
        (-16.832, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311361A/example-1")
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
