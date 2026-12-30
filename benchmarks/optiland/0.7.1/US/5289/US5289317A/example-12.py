"""Zoom lens, 11 elements, 36.2 to 101.85 mm, f/2.9 to 6.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d16, d22
    1: (18.75, 7.81, 11.416528),
    2: (8.67, 2.25, 33.21672),
    3: (0.3, 0.35, 59.484036),
}


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-72.16, 1.7, 1.6968),  # 1
        (24.97, 2.98, None),
        (29.68, 3.55, 1.68893),
        (138.53, d4, None),
        (44.5, 3.03, 1.51633),  # 5
        (-58.21, 0.2, None),
        (25.72, 2.76, 1.57135),
        (56.85, 1.0, None),
        (58.72, 3.96, 1.58144),
        (-22.55, 1.3, 1.84666),  # 10
        (89.41, 1.74, None),
        (INF, 4.23, None),
        (32.19, 1.2, 1.834),
        (21.45, 1.29, None),
        (46.5, 3.16, 1.62004),  # 15
        (-36.12, d16, None),
        (410.84, 3.22, 1.64769),
        (-28.01, 3.21, None),
        (-21.7, 1.2, 1.744),
        (67.74, 4.28, None),  # 20
        (-17.96, 1.5, 1.62299),
        (-27.36, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-12")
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
