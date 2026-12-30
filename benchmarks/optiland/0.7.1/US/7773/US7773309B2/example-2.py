"""Zoom projection lens, 13 elements, focal length 1 to 1.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d15, d22, d26
    1: (0.54313, 0.25755, 0.45058, 0.00576, -0.01178752),
    2: (0.34318, 0.11368, 0.58967, 0.21048, -0.01710729),
    3: (0.25735, 0.01927, 0.67514, 0.30526, -0.02064139),
}


def rows(d6, d11, d15, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (1.3321, 0.29633, 1.80642),  # 1
        (5.3184, 0.01936, None),
        (2.4473, 0.08712, 1.59143),
        (0.6838, 0.31997, None),
        (-2.1461, 0.05421, 1.59143),  # 5
        (1.3686, d6, None),
        (-1.6477, 0.05615, 1.81264),
        (0.968, 0.26608, 1.72794),
        (-1.3966, 0.00387, None),
        (1.2151, 0.12958, 1.80642),  # 10
        (8.5668, d11, None),
        (2.0171, 0.08015, 1.48915),
        (6.6734, 0.14886, None),
        (5.12, 0.05212, 1.59143),
        (-8.4492, d15, None),  # 15
        (1.252, 0.05807, 1.48915),
        (0.8063, 0.15936, None),
        (-0.5114, 0.04162, 1.81264),
        (2.1535, 0.21358, 1.48915),
        (-0.7456, 0.00386, None),  # 20
        (13.7806, 0.19441, 1.71615),
        (-1.0394, d22, None),
        (1.9821, 0.14209, 1.81264),
        (-7.2359, 0.34828, None),
        (INF, 0.91574, 1.51825),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7773309B2/example-2")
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
