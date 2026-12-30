"""Zoom lens, 18 elements, 35.12 to 104.97 mm, f/3.5 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d22, d28, d30
    1: (2.0, 31.67, 7.86, 0.2, 35.32252),
    2: (16.5, 20.29, 4.74, 14.7, 35.32625),
    3: (30.0, 6.5, 5.02, 28.2, 35.3403),
}


def rows(d5, d12, d22, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (1546.649, 2.0, 1.80518),  # 1
        (115.765, 5.0, 1.6223),
        (-293.7, 0.2, None),
        (53.459, 6.0, 1.6968),
        (241.557, d5, None),  # 5
        (384.404, 1.2, 1.816),
        (18.799, 6.55, None),
        (-71.048, 2.3, 1.80518),
        (-38.523, 1.2, 1.816),
        (24025.37, 0.2, None),  # 10
        (34.507, 2.5, 1.80518),
        (90.541, d12, None),
        (42.406, 4.5, 1.62299),
        (-21.548, 1.0, 1.80518),
        (-50.909, 0.2, None),  # 15
        (29.656, 3.0, 1.6968),
        (-112.68, 3.32, None),
        (5325.193, 2.5, 1.80518),
        (-29.859, 1.2, 1.816),
        (68.876, 2.6, None),  # 20
        (-31.877, 1.0, 1.7859),
        (41.754, d22, None),
        (-57.355, 3.0, 1.713),
        (-26.48, 1.0, 1.80518),
        (-29.914, 0.2, None),  # 25
        (268.952, 1.0, 1.834),
        (22.095, 6.5, 1.51633),
        (-54.4, d28, None),
        (41.811, 7.0, 1.51633),
        (228.144, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4501475A/embodiment-6")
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
