"""Miniature camera lens, 5 elements, 1.883 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.39746, 0.135386, -0.014062, 0.104841, -0.0984092, -0.0348617, 0.196253, -0.119462),
    2: (0.0, 0.148926, 0.149991, 0.272808, -0.218826, 0.532512, 0.654827, 1.35023),
    3: (0.0, 0.00180802, 0.202861, 0.114747, -0.742348, 3.41062, -1.28476, -4.81488),
    4: (0.0, -0.163235, -0.123685, 0.58395, -0.183919, -0.565425, -4.44073, -0.64584),
    6: (0.0, -1.23743, 1.4578, -5.6777, 4.13475, 0.361692, 3.13013, -1.58289),
    7: (-32.5316, -0.341237, 0.266984, -0.139377, -0.0940311, 0.328711, 0.494995, -0.704954),
    8: (0.0, -0.120728, 0.0677689, 0.217182, -0.10194, -0.104839, 0.101297, -0.0226902),
    9: (-3.21056, -0.426344, 0.365135, -0.167677, 0.0138782, 0.145857, 0.0769914, -0.0665587),
    10: (-5.39935, -0.174615, 0.0943986, -0.00928072, -0.0237686, 0.00239528, 0.00526031, -0.00110088),
    11: (-3.85869, -0.168571, 0.0924963, -0.0479325, 0.00961363, 0.000166219, -0.000796961, 0.000242628),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.69709, 0.23, 1.525),  # 1
    (1.30663, 0.541, None),
    (1.08086, 0.391, 1.544),
    (17.89381, 0.004, None),
    (INF, 0.337, None),  # 5
    (-3.89586, 0.23, 1.632),
    (1.77497, 0.02, None),
    (3.23151, 1.025, 1.515),
    (-0.53716, 0.02, None),
    (1.23669, 0.346, 1.532),  # 10
    (0.46371, 0.477, None),
    (INF, 0.21, 1.517),
    (INF, 0.1, None),
    (INF, 0.4, 1.517),
    (INF, 0.1, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9046639B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
# From surface 11, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
print(json.dumps(out))
