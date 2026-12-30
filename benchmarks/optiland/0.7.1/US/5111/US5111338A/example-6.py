"""Zoom lens, 13 elements, 28.8 to 194 mm, f/4.1 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21, d27
    1: (43.1, 2.96, 6.65, 7.002904),
    2: (10.32, 4.78, 1.41, 43.99045),
    3: (0.94, 1.8, 3.73, 94.99428),
}


def rows(d4, d15, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-555.76, 1.47, 1.804),  # 1
        (26.88, 3.2, None),
        (29.16, 4.2, 1.80518),
        (50.39, d4, None),
        (34.65, 4.04, 1.48749),  # 5
        (-180.3, 0.07, None),
        (18.38, 5.26, 1.48749),
        (89.22, 0.07, None),
        (19.87, 3.68, 1.51633),
        (52.82, 2.38, None),  # 10
        (INF, 0.92, None),
        (-145.45, 1.11, 2.02244),
        (15.36, 1.1, None),
        (23.41, 2.3, 1.51454),
        (121.66, d15, None),  # 15
        (117.94, 2.58, 1.58144),
        (-30.58, 1.17, None),
        (-39.14, 0.67, 1.7725),
        (74.29, 0.13, None),
        (51.54, 2.35, 1.58144),  # 20
        (-74.41, d21, None),
        (41.01, 4.13, 1.72825),
        (-87.39, 2.94, None),
        (-22.38, 1.07, 1.71299),
        (-257.2, 1.92, None),  # 25
        (-44.1, 1.34, 1.6968),
        (-739.08, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5111338A/example-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:4]))
out["f_g2"] = focal_length(build(table[4:15]))
out["f_g3"] = focal_length(build(table[21:27]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
