"""Zoom projection lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15, d17, d26
    1: (13.422, 4.412, 5.836, 13.681, 17.621376),
    2: (7.111, 14.912, 3.843, 11.503, 17.684729),
    3: (2.398, 23.191, 4.47, 7.311, 17.500718),
}


def rows(d6, d12, d15, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (166.01, 5.0, 1.7552),  # 1
        (-180.92, 0.2, None),
        (68.515, 2.0, 1.48749),
        (22.668, 9.7, None),
        (-32.561, 2.0, 1.65844),  # 5
        (-384.936, d6, None),
        (63.594, 9.1, 1.717),
        (-24.694, 2.5, 1.84666),
        (-62.012, 4.6, None),
        (85.31, 4.6, 1.7859),  # 10
        (-140.529, 0.2, None),
        (INF, d12, None),
        (-103.362, 5.0, 1.84666),
        (-29.53, 2.0, 1.60342),
        (-168.539, d15, None),  # 15
        (-31.396, 2.0, 1.58144),
        (122.715, d17, None),
        (-94.312, 2.0, 1.84666),
        (46.069, 11.3, 1.48749),
        (-47.449, 1.0, None),  # 20
        (-282.025, 5.2, 1.62041),
        (-81.646, 0.2, None),
        (72.568, 10.8, 1.72342),
        (-130.034, 0.0, None),
        (INF, 44.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075653A/lens-table-6")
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
