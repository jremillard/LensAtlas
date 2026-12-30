"""Zoom lens, 13 elements, 36 to 102 mm, f/3.5 to 4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d24
    1: (1.57, 25.88, 56.694559),
    2: (8.89, 18.56, 62.14684),
    3: (23.5, 3.95, 70.342708),
}


def rows(d5, d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (94.075, 2.0, 1.80518),  # 1
        (47.054, 11.0, 1.64),
        (-395.19, 0.22, None),
        (61.818, 4.67, 1.64),
        (182.624, d5, None),  # 5
        (104.352, 1.45, 1.883),
        (26.817, 4.97, None),
        (-49.373, 1.39, 1.6968),
        (20.728, 2.03, None),
        (25.443, 3.0, 1.84666),  # 10
        (97.28, d11, None),
        (-59.292, 2.21, 1.51118),
        (-46.658, 0.28, None),
        (223.96, 2.42, 1.59551),
        (-64.805, 0.1, None),  # 15
        (24.003, 3.81, 1.80518),
        (154.889, 1.77, None),
        (-83.886, 2.0, 1.80518),
        (33.658, 5.35, None),
        (129.048, 0.96, 1.80518),  # 20
        (22.365, 5.57, 1.51633),
        (-31.991, 2.9, None),
        (-66.858, 2.35, 1.6398),
        (-36.275, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348082A/example-1")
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
