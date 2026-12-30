"""Zoom lens, 11 elements, 36.2 to 110 mm, f/2.8 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20, d22
    1: (18.34, 9.84, 1.14, 9.100333),
    2: (7.74, 3.17, 26.1, 9.076146),
    3: (0.99, 0.5, 56.2, 9.082737),
}


def rows(d4, d14, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-76.01, 1.7, 1.7725),  # 1
        (27.71, 3.09, None),
        (33.47, 4.01, 1.72825),
        (398.82, d4, None),
        (48.22, 2.86, 1.51633),  # 5
        (-80.36, 0.2, None),
        (31.99, 5.56, 1.57135),
        (-24.9, 2.62, 1.84666),
        (439.82, 3.0, None),
        (INF, 3.18, None),  # 10
        (59.98, 3.03, 1.834),
        (27.72, 0.68, None),
        (52.79, 2.91, 1.69895),
        (-42.04, d14, None),
        (133.61, 3.5, 1.58144),  # 15
        (-38.23, 5.74, None),
        (-23.5, 1.2, 1.834),
        (-2030.23, 1.32, None),
        (-57.26, 1.5, 1.62299),
        (70.66, d20, None),  # 20
        (74.63, 2.79, 1.60311),
        (212.84, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5078481A/embodiment-2")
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
