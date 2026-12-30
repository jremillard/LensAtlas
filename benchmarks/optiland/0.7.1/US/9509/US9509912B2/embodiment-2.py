"""Zoom lens, 15 elements, 56.53 to 241.99 mm, f/4.16 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d22, d26
    1: (7.0, 28.48, 18.2, 2.0, 4.77),
    2: (39.0, 12.29, 10.96, 4.77, 25.43),
    3: (57.0, 1.0, 12.42, 3.67, 36.36),
}


def rows(d5, d10, d16, d22, d26):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (82.406, 3.78, 1.48749),  # 1
        (-1441.511, 0.15, None),
        (102.85, 1.5, 1.65412),
        (43.321, 5.16, 1.497),
        (434.728, d5, None),  # 5
        (-390.425, 1.0, 1.72916),
        (20.102, 3.19, 1.84666),
        (48.621, 1.97, None),
        (-44.138, 1.0, 1.804),
        (243.626, d10, None),  # 10
        (59.668, 3.09, 1.72916),
        (-57.807, 5.02, None),
        (31.185, 3.91, 1.48749),
        (-37.629, 1.0, 1.90366),
        (107.506, 5.12, None),  # 15
        (INF, d16, None),
        (-402.067, 1.0, 1.7495),
        (38.772, 0.67, None),
        (87.555, 3.7, 1.60311),
        (-36.374, 1.47, None),  # 20
        (25.406, 2.22, 1.54072),
        (89.105, d22, None),
        (-42.175, 1.3, 1.80518),
        (-29.178, 4.27, None),
        (-26.375, 0.7, 1.51823),  # 25
        (40.439, d26, None),
        (80.255, 1.66, 1.68893),
        (210.811, 37.0, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9509912B2/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
