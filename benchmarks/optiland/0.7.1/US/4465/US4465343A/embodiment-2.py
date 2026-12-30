"""Zoom lens, 14 elements, 24.5 to 49 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d11, d22, d25
    1: (24.33, 1.0, 38.091573),
    2: (10.32, 5.97, 44.594203),
    3: (1.0, 14.04, 53.161519),
}


def rows(d11, d22, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (88.532, 4.5, 1.60311),  # 1
        (333.478, 0.18, None),
        (41.242, 1.4, 1.7885),
        (17.833, 8.2, None),
        (112.777, 1.2, 1.78831),  # 5
        (27.174, 3.8, None),
        (-240.697, 2.3, 1.7106),
        (-118.251, 0.8, 1.6405),
        (145.701, 0.2, None),
        (30.759, 3.5, 1.71736),  # 10
        (149.922, d11, None),
        (63.142, 2.3, 1.6),
        (-396.135, 0.1, None),
        (28.631, 2.8, 1.6),
        (67.091, 0.1, None),  # 15
        (24.109, 2.6, 1.72),
        (58.24, 4.0, None),
        (-69.197, 2.3, 1.80518),
        (-25.828, 0.8, 1.7569),
        (20.042, 2.4, None),  # 20
        (137.27, 3.3, 1.6),
        (-25.178, d22, None),
        (70.276, 2.2, 1.48749),
        (-70.387, 0.8, 1.6398),
        (-241.748, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4465343A/embodiment-2")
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
