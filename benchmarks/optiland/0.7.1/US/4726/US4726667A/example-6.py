"""Zoom lens, 13 elements, 28.8 to 82 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d7, d12, d17, d22
    1: (42.72, 3.16, 17.69, 36.928575),
    2: (13.97, 8.59, 11.69, 51.493581),
    3: (2.07, 16.5, 6.69, 65.334559),
}


def rows(d7, d12, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (358.042, 3.37, 1.6779),  # 1
        (-1273.88, 0.1, None),
        (141.158, 1.97, 1.883),
        (31.662, 7.32, None),
        (-838.421, 1.94, 1.48749),  # 5
        (26.583, 5.85, 1.80518),
        (49.448, d7, None),
        (52.059, 3.89, 1.6779),
        (-124.768, 0.1, None),
        (37.228, 6.95, 1.72916),  # 10
        (-30.945, 1.77, 1.80518),
        (785.392, d12, None),
        (-50.586, 2.33, 1.76182),
        (-22.313, 1.4, 1.51633),
        (58.77, 0.78, None),  # 15
        (-253.865, 1.22, 1.79952),
        (99.861, d17, None),
        (96.26, 8.08, 1.56873),
        (-15.752, 1.49, 1.834),
        (-42.978, 0.1, None),  # 20
        (-1556.06, 2.5, 1.834),
        (-94.118, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726667A/example-6")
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
