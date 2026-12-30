"""Reproduction lens, 6 elements, 169.94 mm, f/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d13
    1: (3.1, 8.569, 9.819, 1.85, 490.7429),
    2: (0.5, 11.17, 11.17, 0.5, 357.3361),
    3: (1.85, 9.819, 8.569, 3.1, 230.2981),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-58.952, 3.225, 1.72342),  # 1
        (-439.204, d2, None),
        (260.95, 11.534, 1.743),
        (-62.276, d4, None),
        (-42.449, 8.072, 1.71736),  # 5
        (-53.387, 0.5, None),
        (INF, 0.5, None),
        (53.387, 8.072, 1.71736),
        (42.449, d9, None),
        (62.276, 11.534, 1.7433),  # 10
        (-260.95, d11, None),
        (439.204, 3.225, 1.72342),
        (58.952, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4997265A/embodiment-8")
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
