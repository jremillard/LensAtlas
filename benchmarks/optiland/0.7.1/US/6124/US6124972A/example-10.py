"""Zoom lens, 13 elements, 35.6 to 101.97 mm, f/3.6 to 4.6. Optiland 0.7.1.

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
    1: (2.5, 14.5, 9.3, 40.035675),
    2: (17.66, 6.34, 7.8, 49.678714),
    3: (24.5, 1.5, 8.1, 54.215479),
}


def rows(d5, d13, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (220.0, 2.5, 1.80518),  # 1
        (61.24, 8.0, 1.51633),
        (-134.3, 0.2, None),
        (37.37, 4.8, 1.6968),
        (91.27, d5, None),  # 5
        (57.75, 1.5, 1.6968),
        (14.23, 4.4, None),
        (-46.08, 1.2, 1.6968),
        (33.37, 1.0, None),
        (26.83, 2.9, 1.84666),  # 10
        (-323.36, 1.5, None),
        (-23.12, 1.2, 1.7725),
        (-48.97, d13, None),
        (INF, 1.0, None),
        (30.87, 3.7, 1.51633),  # 15
        (-45.12, 0.2, None),
        (31.86, 5.2, 1.51633),
        (-16.35, 1.2, 1.834),
        (202.89, d19, None),
        (-53.43, 3.3, 1.60311),  # 20
        (-19.1, 0.2, None),
        (56.4, 3.0, 1.6516),
        (-78.57, 5.2, None),
        (-18.51, 1.5, 1.8061),
        (-72.51, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124972A/example-10")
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
