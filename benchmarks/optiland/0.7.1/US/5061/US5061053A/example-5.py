"""Zoom lens, 10 elements, 72 to 194.98 mm, f/4.1 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d18
    1: (9.58, 22.97, 39.710883),
    2: (31.75, 10.68, 52.365546),
    3: (38.62, 3.0, 66.347844),
}


def rows(d4, d9, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (58.574, 2.5, 1.80518),  # 1
        (40.482, 2.04, None),
        (42.21, 9.35, 1.51633),
        (-200.346, d4, None),
        (-83.397, 1.5, 1.6968),  # 5
        (53.348, 2.3, None),
        (-50.94, 1.6, 1.6968),
        (29.231, 3.9, 1.76182),
        (-1107.304, d9, None),
        (67.999, 4.46, 1.55963),  # 10
        (-67.999, 0.1, None),
        (43.877, 5.37, 1.51633),
        (-43.877, 1.7, 1.80518),
        (-982.958, 33.71, None),
        (77.36, 4.54, 1.5569),  # 15
        (-146.348, 12.5, None),
        (-26.991, 1.7, 1.58913),
        (-89.841, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5061053A/example-5")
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
