"""Zoom projection lens, 15 elements, focal length 1 to 1.64, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d33
    1: (0.0828, 0.984, 0.1774, 0.1958, -5.50382e-05),
    2: (0.5495, 0.5966, 0.1706, 0.1234, -5.39884e-05),
    3: (0.9772, 0.2493, 0.1065, 0.107, -5.41321e-05),
}


def rows(d6, d12, d16, d18, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (8.0236, 0.0846, 1.80518),  # 1
        (2.4021, 0.1098, None),
        (2.5188, 0.3442, 1.48749),
        (27.5114, 0.0065, None),
        (3.0105, 0.3037, 1.8061),  # 5
        (-54.5766, d6, None),
        (5.7105, 0.0578, 1.497),
        (1.1335, 0.298, None),
        (-5.8525, 0.0535, 1.497),
        (0.9863, 0.0846, None),  # 10
        (1.0456, 0.1485, 1.7725),
        (2.1641, d12, None),
        (-1.912, 0.0369, 1.5168),
        (1.2238, 0.42, None),
        (3.2026, 0.0616, 1.834),  # 15
        (-13.2687, d16, None),
        (3.9876, 0.0963, 1.64769),
        (-5.6819, d18, None),
        (INF, 1.1919, None),
        (-12.0023, 0.063, 1.804),  # 20
        (2.4821, 0.0341, None),
        (2.6795, 0.167, 1.497),
        (-2.6795, 0.0065, None),
        (4.6806, 0.2531, 1.497),
        (-1.3691, 0.055, None),  # 25
        (-1.2992, 0.0518, 1.80518),
        (-2.563, 0.0065, None),
        (8.4831, 0.1586, 1.497),
        (-3.2931, 0.3159, None),
        (3.7703, 0.1177, 1.48749),  # 30
        (-22.0184, 0.4553, None),
        (INF, 2.18, 1.68893),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7672062B2/example-2")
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
