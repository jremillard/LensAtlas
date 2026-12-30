"""Zoom lens, 8 elements, 22.2 to 9.2 mm, f/1.71 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (13.316, 2.7, 0.7213359),
    2: (8.211, 9.666, 0.7215198),
    3: (1.0, 13.743, 0.7216632),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.974, 1.3, 1.84666),  # 1
        (16.978, 1.2, None),
        (19.394, 4.9, 1.713),
        (-119.47, d4, None),
        (-85.161, 0.9, 1.7725),  # 5
        (8.127, 1.5, None),
        (8.753, 2.4, 1.84666),
        (11.363, d8, None),
        (INF, 1.6, None),
        (-84.542, 2.3, 1.7725),  # 10
        (-16.024, 0.1, None),
        (8.265, 2.9, 1.7725),
        (-273.002, 0.4, None),
        (-38.094, 3.5, 1.80518),
        (6.241, 1.0, None),  # 15
        (13.884, 2.9, 1.78831),
        (-27.012, 1.5, None),
        (INF, 8.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-11")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
