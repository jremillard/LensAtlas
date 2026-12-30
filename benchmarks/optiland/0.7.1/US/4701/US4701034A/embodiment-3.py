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
    1: (0.6, 12.7201, 4.888, 23.294774),
    2: (8.647, 4.953, 4.594, 23.308551),
    3: (14.529, 2.849, 0.854, 23.26204),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (82.838, 1.16, 1.80518),  # 1
        (28.9584, 7.3, 1.62012),
        (-243.9198, 0.17, None),
        (28.9601, 5.6, 1.62374),
        (203.8797, d5, None),  # 5
        (29.0358, 1.04, 1.734),
        (11.4509, 3.95, None),
        (-21.5434, 1.04, 1.6968),
        (16.1419, 3.1, 1.84666),
        (327.0857, d10, None),  # 10
        (-15.1829, 1.0, 1.6968),
        (-38.3036, d12, None),
        (50.2085, 2.6726, 1.762),
        (-29.8907, 0.6433, None),
        (INF, 2.0, None),  # 15
        (20.1914, 5.5367, 1.6968),
        (2178.699, 0.8, None),
        (-25.1867, 1.4025, 1.84666),
        (18.2541, 1.8967, None),
        (89.3959, 3.0, 1.62041),  # 20
        (-41.7577, 6.1391, None),
        (-2160.7673, 3.649, 1.56873),
        (-20.1024, 0.1342, None),
        (28.7875, 3.3002, 1.48749),
        (-98.5889, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4701034A/embodiment-3")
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
