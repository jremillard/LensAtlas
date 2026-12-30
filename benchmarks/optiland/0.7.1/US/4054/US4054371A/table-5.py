"""Zoom lens, 11 elements, 26.511 to 53.022 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d13, d21
    1: (0.493, 22.987, 3.834, 33.73277),
    2: (20.493, 2.987, 3.834, 33.7335),
}


def rows(d6, d11, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (79.888, 1.0, 1.48749),  # 1
        (40.538, 6.0, None),
        (-33.408, 1.0, 1.48749),
        (35.505, 0.5, None),
        (44.434, 2.577, 1.58267),  # 5
        (183.286, d6, None),
        (127.766, 4.6, 1.62041),
        (-27.179, 1.0, 1.80518),
        (-51.099, 0.101, None),
        (49.983, 2.859, 1.6779),  # 10
        (-76.962, d11, None),
        (-39.175, 1.0, 1.48749),
        (46.117, d13, None),
        (INF, 7.85, 1.5168),
        (INF, 0.5, None),  # 15
        (27.203, 1.7, 1.72124),
        (-64.008, 4.7, None),
        (-17.657, 1.0, 1.74),
        (32.968, 1.8, None),
        (445.167, 2.342, 1.6935),  # 20
        (-15.553, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4054371A/table-5")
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
