"""Zoom lens, 13 elements, 35.97 to 101.72 mm, f/4.4 to 4.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d19, d25
    1: (2.0, 19.5, 9.3, 40.093663),
    2: (11.8, 7.6, 8.18, 53.160622),
    3: (17.7, 1.5, 8.84, 58.621427),
}


def rows(d5, d13, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (107.93, 2.5, 1.80518),  # 1
        (48.11, 7.6, 1.51633),
        (-583.75, 0.2, None),
        (34.64, 5.9, 1.51633),
        (289.32, d5, None),  # 5
        (153.82, 1.5, 1.6968),
        (15.13, 5.2, None),
        (-64.57, 1.2, 1.6968),
        (46.43, 0.5, None),
        (26.72, 3.2, 1.84666),  # 10
        (351.36, 2.0, None),
        (-25.55, 1.2, 1.6968),
        (-47.49, d13, None),
        (INF, 1.0, None),
        (27.73, 2.9, 1.6968),  # 15
        (-58.49, 0.2, None),
        (35.28, 3.7, 1.51633),
        (-18.24, 1.2, 1.834),
        (59.6, d19, None),
        (-79.17, 3.0, 1.6968),  # 20
        (-18.64, 0.2, None),
        (41.35, 2.8, 1.60311),
        (-142.91, 2.0, None),
        (-18.21, 1.2, 1.744),
        (279.13, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124972A/example-11")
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
