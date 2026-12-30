"""Zoom lens, 15 elements, 81.39 to 195.53 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d26
    1: (3.04, 37.29, 8.98, 46.071117),
    2: (25.34, 22.95, 3.72, 46.071032),
    3: (39.38, 1.26, 13.06, 46.07173),
}


def rows(d5, d10, d13, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (253.45, 3.0, 1.80518),  # 1
        (91.71, 7.1, 1.58913),
        (-171.64, 0.12, None),
        (76.21, 4.0, 1.58913),
        (189.71, d5, None),  # 5
        (-297.1, 1.65, 1.713),
        (60.5, 3.42, None),
        (-73.78, 1.65, 1.713),
        (38.47, 4.1, 1.80518),
        (281.86, d10, None),  # 10
        (101.41, 1.7, 1.64769),
        (34.35, 6.2, 1.58913),
        (-131.0, d13, None),
        (INF, 1.4, None),
        (47.86, 3.5, 1.58267),  # 15
        (-863.62, 0.15, None),
        (44.11, 7.68, 1.61272),
        (279.75, 2.96, None),
        (-396.11, 4.67, 1.72825),
        (39.49, 9.11, None),  # 20
        (69.38, 3.0, 1.6668),
        (97.08, 2.18, 1.48749),
        (27.75, 34.08, None),
        (67.11, 5.8, 1.51742),
        (-52.1, 2.02, 1.83481),  # 25
        (-128.37, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4650291A/example-2")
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
