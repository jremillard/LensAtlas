"""Zoom lens, 10 elements, 76.5 to 147 mm, f/4.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16, d19
    1: (4.3, 15.122, 19.115, 36.207948),
    2: (16.056, 9.898, 12.583, 47.964117),
    3: (34.537, 2.5, 1.5, 66.44265),
}


def rows(d4, d10, d16, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (43.03, 1.8, 1.80518),  # 1
        (31.921, 1.0, None),
        (33.537, 5.0, 1.62135),
        (2340.933, d4, None),
        (-32.669, 1.4, 1.7885),  # 5
        (36.653, 1.85, None),
        (-102.068, 1.688, 1.57135),
        (239.542, 0.25, None),
        (51.614, 3.5, 1.8075),
        (-42.375, d10, None),  # 10
        (-174.687, 2.5, 1.4952),
        (-36.47, 0.12, None),
        (73.08, 4.8, 1.4952),
        (-24.742, 0.6, None),
        (-23.62, 1.5, 1.84666),  # 15
        (-39.051, d16, None),
        (-96.641, 3.3, 1.67339),
        (-27.905, 1.8, 1.6516),
        (41.773, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-12")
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
