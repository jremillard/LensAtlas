"""Zoom lens, 9 elements, 6.27 to 11.95 mm, f/3.91 to 3.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16, d18
    1: (0.67, 7.62, 3.08, 3.18, 0.708456),
    2: (3.91, 4.37, 2.6, 3.67, 0.701967),
    3: (7.16, 1.13, 2.21, 4.05, 0.708271),
}


def rows(d3, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (16.387, 0.7, 1.84666),  # 1
        (11.546, 2.84, 1.804),
        (56.143, d3, None),
        (36.35, 0.5, 1.84666),
        (4.652, 2.24, None),  # 5
        (-10.299, 0.5, 1.51633),
        (6.292, 2.37, 1.84666),
        (-37.952, d8, None),
        (INF, 0.7, None),
        (6.183, 1.5, 1.883),  # 10
        (-38.045, 0.31, None),
        (7.826, 1.49, 1.60562),
        (-4.029, 1.27, 1.84666),
        (4.0, d14, None),
        (24.927, 1.66, 1.883),  # 15
        (-10.044, d16, None),
        (INF, 2.21, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106521B2/embodiment-3")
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
