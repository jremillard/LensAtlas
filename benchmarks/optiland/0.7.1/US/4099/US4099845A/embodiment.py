"""Zoom lens, 25 elements, 11.048 to 85.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26
EPD = 0.55  # no value depends on it

POSITIONS = {  # d14, d22, d25, d44
    1: (0.93, 0.63, 54.94, 6.23),
    2: (54.7, 0.56, 1.2, 6.23),
}


def rows(d14, d22, d25, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (108.33, 2.2, 1.6968),  # 1
        (39.89, 18.59, None),
        (-133.94, 2.2, 1.64),
        (104.06, 0.2, None),
        (63.58, 5.42, 1.7552),  # 5
        (119.05, 6.93, None),
        (-256.15, 6.05, 1.64),
        (-71.72, 9.98, None),
        (91.28, 2.0, 1.84666),
        (44.17, 0.3, None),  # 10
        (45.31, 10.7, 1.64),
        (10744.54, 0.2, None),
        (61.85, 8.2, 1.64),
        (-341.47, d14, None),
        (49.11, 1.0, 1.7725),  # 15
        (18.1, 6.73, None),
        (-95.9, 5.0, 1.51118),
        (-15.39, 0.8, 1.7725),
        (107.35, 3.29, None),
        (-18.4, 0.8, 1.6968),  # 20
        (171.64, 2.74, 1.92286),
        (-42.33, d22, None),
        (-205.29, 5.8, 1.56873),
        (-20.12, 1.3, 1.80518),
        (-26.75, d25, None),  # 25
        (INF, 1.2, None),
        (39.93, 8.64, 1.6398),
        (-46.85, 1.4, 1.7725),
        (47.16, 5.3, None),
        (309.5, 6.54, 1.48749),  # 30
        (-38.22, 1.4, 1.8061),
        (-79.47, 0.29, None),
        (432.87, 4.43, 1.51633),
        (-89.34, 18.4, None),
        (92.89, 8.8, 1.48749),  # 35
        (-31.68, 1.5, 1.8061),
        (79.14, 0.3, None),
        (57.15, 8.69, 1.51633),
        (-46.05, 0.2, None),
        (56.22, 1.4, 1.7725),  # 40
        (26.29, 10.76, 1.51633),
        (-87.86, 6.0, None),
        (INF, 72.6, 1.51633),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4099845A/embodiment")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
