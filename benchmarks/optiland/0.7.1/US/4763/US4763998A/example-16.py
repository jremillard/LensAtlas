"""Zoom lens, 15 elements, 1 to 7.6 mm, f/1.45 to 1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d28
    1: (0.169, 4.734, 0.467, 0.5950627),
    2: (1.516, 2.812, 1.042, 0.5954996),
    3: (2.454, 0.803, 2.114, 0.5937476),
}


def rows(d5, d10, d15, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (9.0182, 0.2155, 1.80518),  # 1
        (3.6301, 0.7182, 1.60311),
        (-466.7563, 0.0135, None),
        (4.0205, 0.5746, 1.6968),
        (32.3816, d5, None),  # 5
        (INF, 0.0988, 1.7725),
        (1.6411, 0.4182, None),
        (-2.2175, 0.0898, 1.7725),
        (1.8445, 0.404, 1.84666),
        (-39.4252, d10, None),  # 10
        (29.6558, 0.1257, 1.84666),
        (3.4178, 0.808, 1.6935),
        (-3.4184, 0.0135, None),
        (3.7126, 0.4489, 1.7725),
        (-172.6061, d15, None),  # 15
        (INF, 0.3477, None),
        (-2.5609, 0.1077, 1.6968),
        (-20.1238, 0.889, None),
        (-12.0853, 0.404, 1.64769),
        (-2.49, 0.655, None),  # 20
        (-15.712, 0.0898, 1.84666),
        (1.8773, 0.1622, None),
        (5.8664, 0.3591, 1.48749),
        (-2.0975, 0.0135, None),
        (1.8748, 0.404, 1.48749),  # 25
        (-9.4738, 0.4489, None),
        (INF, 0.5387, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-16")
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
