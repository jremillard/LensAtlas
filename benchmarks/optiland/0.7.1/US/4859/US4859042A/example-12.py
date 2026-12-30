"""Zoom lens, 13 elements, 10.18 to 29.82 mm, f/1.6 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.51  # no value depends on it

POSITIONS = {  # d5, d10, d21, d25, d27
    1: (0.3, 14.73, 4.73, 2.5, 10.852926),
    2: (11.55, 3.48, 5.36, 1.88, 10.858031),
}


def rows(d5, d10, d21, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (79.56, 1.3, 1.80518),  # 1
        (25.86, 5.5, 1.62299),
        (-79.75, 0.15, None),
        (22.44, 4.1, 1.62374),
        (92.67, d5, None),  # 5
        (81.25, 0.7, 1.7859),
        (9.33, 2.8, None),
        (-11.43, 0.6, 1.70154),
        (11.8, 2.4, 1.84666),
        (-35.32, d10, None),  # 10
        (-7.24, 0.65, 1.713),
        (-9.3, 0.15, None),
        (-21.27, 2.1, 1.5927),
        (-12.35, 1.0, None),
        (INF, 1.5, None),  # 15
        (16.8, 4.0, 1.6223),
        (-81.1, 0.15, None),
        (17.04, 2.9, 1.51742),
        (-216.54, 0.68, None),
        (-64.69, 0.7, 1.84666),  # 20
        (11.7, d21, None),
        (47.83, 2.7, 1.51633),
        (-23.75, 0.15, None),
        (16.08, 2.4, 1.48749),
        (-281.01, d25, None),  # 25
        (INF, 5.5, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4859042A/example-12")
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
