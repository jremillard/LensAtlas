"""Zoom lens, 13 elements, 14 to 42 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12, d25
    1: (0.6, 12.8886, 4.5293, 23.294015),
    2: (8.516, 5.006, 4.484, 23.306075),
    3: (14.296, 2.865, 0.854, 23.29012),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (82.6129, 1.16, 1.80518),  # 1
        (29.2181, 7.3, 1.62012),
        (-246.0953, 0.17, None),
        (28.4664, 5.6, 1.62012),
        (217.2658, d5, None),  # 5
        (34.0022, 1.04, 1.734),
        (11.4972, 3.95, None),
        (-20.9945, 1.04, 1.6935),
        (16.3829, 3.1, 1.84666),
        (646.6454, d10, None),  # 10
        (-14.2623, 1.0, 1.6968),
        (-30.9806, d12, None),
        (50.7675, 2.6656, 1.7495),
        (-30.6539, 0.5921, None),
        (INF, 2.0, None),  # 15
        (19.184, 5.6618, 1.6935),
        (3649.8366, 0.8, None),
        (-24.4207, 1.4073, 1.84666),
        (18.4904, 3.8044, None),
        (80.9804, 3.0, 1.56873),  # 20
        (-23.6744, 4.32, None),
        (-81.0091, 3.6442, 1.48749),
        (-19.6764, 0.1342, None),
        (28.3524, 3.3101, 1.48749),
        (-150.6774, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4701034A/embodiment-5")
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
