"""Zoom projection lens for liquid crystal panels, f = 104.1 to 166.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17
    1: (50.47, 0.0, 198.0),
    2: (4.61, 78.35, 198.0),
}


def rows(d6, d16, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (107.552, 3.8, 1.60311),  # 1
        (51.599, 9.47, None),
        (546.693, 3.0, 1.60311),
        (67.168, 18.34, None),
        (69.754, 7.3, 1.80518),  # 5
        (103.771, d6, None),
        (132.689, 7.3, 1.58144),
        (-119.046, 26.1, None),
        (-52.52, 2.5, 1.80518),
        (-190.633, 16.44, None),  # 10
        (-247.16, 3.0, 1.76182),
        (1274.621, 4.04, None),
        (-138.731, 7.5, 1.60311),
        (-55.617, 0.2, None),
        (353.457, 7.25, 1.60311),  # 15
        (-134.818, d16, None),
        (INF, d17, None),
        (175.601, 12.0, 1.51633),
        (INF, 16.15106, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5926316A/example-2")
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
