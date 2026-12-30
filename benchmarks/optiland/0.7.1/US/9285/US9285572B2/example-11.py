"""Zoom lens, 17 elements, 1 to 22.1 mm, f/1.68 to 3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d16, d25, d30
    1: (0.22, 11.29, 2.27, 0.49),
    2: (8.61, 2.9, 0.77, 1.99),
    3: (11.32, 0.19, 1.75, 1.01),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    29: (-1.023113295, -0.00076209072, 0.00047648836, 0.0034854903, 0.00030375556, -0.014131534, 0.013967312, -0.00074580519, -0.0026627225, 0.00011831419, -0.0010504004, 0.0015831751, -0.00043246553, -0.00010548829, 4.4947219e-05),
    30: (-1.7447757, 0.0018396995, -0.0096662857, 0.026185462, -0.028464122, 0.031399525, -0.06294797, 0.075217629, -0.031732358, -0.0079343525, 0.0077023796, 0.0018359033, -0.0023066516, 0.00043854605, 6.598375e-06),
}  # fmt: skip


def rows(d7, d16, d25, d30):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (-117.4514, 0.55, 1.8061),  # 1
        (14.4104, 2.95, 1.497),
        (-35.6536, 0.02, None),
        (18.8695, 1.64, 1.497),
        (-152.9565, 0.02, None),  # 5
        (11.7433, 1.35, 1.804),
        (36.1158, d7, None),
        (10.5034, 0.2, 1.90366),
        (1.9674, 1.14, None),
        (-6.8023, 0.18, 1.883),  # 10
        (9.4588, 0.02, None),
        (4.2949, 0.66, 1.80518),
        (81.7028, 0.13, None),
        (-14.0765, 0.18, 1.83481),
        (3.3906, 0.93, 1.84661),  # 15
        (-18.7327, d16, None),
        (INF, 0.86, None),
        (-7.5959, 0.74, 1.51742),
        (-3.2831, 0.2, 1.83481),
        (-5.2589, 0.53, None),  # 20
        (12.1178, 0.66, 1.80518),
        (-13.0562, 1.23, None),
        (100.841, 0.66, 1.497),
        (-5.0073, 0.22, 1.84661),
        (102.4188, d25, None),  # 25
        (15.1863, 0.49, 1.59522),
        (-40.8556, 0.2, 1.80518),
        (9.4681, 0.1, None),
        (4.7985, 0.88, 1.56867),
        (-5.35, d30, None),  # 30
        (INF, 5.95, 1.51632),
        (INF, 0.0, 1.51632),
        (INF, 0.66, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9285572B2/example-11")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
