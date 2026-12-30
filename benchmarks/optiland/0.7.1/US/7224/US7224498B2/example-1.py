"""Zoom lens for document scanners, 8 elements, 31.67 to 49.85 mm, f/5.41 to 7.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (25.331, 7.041, 14.67),
    2: (2.013, 1.613, 43.447),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (3718.199, 2.0, 1.834),  # 1
        (29.332, 6.92, None),
        (31.269, 3.69, 1.84666),
        (59.256, d4, None),
        (25.443, 3.44, 1.58913),  # 5
        (-142.037, 0.2, None),
        (17.326, 3.25, 1.60311),
        (45.871, 0.56, None),
        (-149.911, 5.82, 1.6727),
        (13.299, 1.8, None),  # 10
        (INF, 0.32, None),
        (18.091, 3.42, 1.48749),
        (-56.815, d13, None),
        (-33.7, 6.04, 1.80518),
        (-24.938, 6.87, None),  # 15
        (-12.702, 4.7, 1.74949),
        (-24.0, -0.2, None),
        (INF, 0.7, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7224498B2/example-1")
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
print(json.dumps(out))
