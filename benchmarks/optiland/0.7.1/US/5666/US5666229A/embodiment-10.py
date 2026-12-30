"""Zoom lens, 10 elements, 38.805 to 110.512 mm, f/4.3 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d19
    1: (2.1349, 3.8931, 2.7628, 15.6901, 9.768808),
    2: (16.3181, 1.3814, 5.2744, 1.5069, 52.3196),
}


def rows(d3, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (42.6786, 3.893, 1.5186),  # 1
        (-42.1558, 1.507, 1.86074),
        (-73.5641, d3, None),
        (-22.9014, 1.256, 1.79668),
        (16.3256, 0.879, None),  # 5
        (17.068, 2.134, 1.80518),
        (99.5856, d7, None),
        (-3716.4597, 1.884, 1.717),
        (-30.9835, d9, None),
        (INF, 1.884, None),  # 10
        (45.5012, 3.518, 1.5186),
        (-10.4209, 1.507, 1.80518),
        (-18.0293, d13, None),
        (-73.3316, 3.14, 1.80518),
        (-26.0305, 2.13, None),  # 15
        (-34.1206, 1.381, 1.84042),
        (-76.7867, 3.316, None),
        (-17.1995, 1.507, 1.77279),
        (-4504.6071, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-10")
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
print(json.dumps(out))
