"""Zoom lens, 7 elements, 68.2 to 36 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (0.62, 62.767805),
    2: (32.49, 42.710722),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-1813.2, 3.3, 1.74),  # 1
        (-148.86, 0.1, None),
        (1368.0, 2.0, 1.7352),
        (22.76, 7.5, None),
        (27.62, 3.2, 1.8052),  # 5
        (39.89, d6, None),
        (39.08, 3.7, 1.67),
        (-303.76, 0.1, None),
        (22.02, 4.5, 1.6779),
        (221.41, 4.0, None),  # 10
        (-69.18, 2.0, 1.8052),
        (18.82, 4.0, None),
        (-1328.3, 3.5, 1.683),
        (-27.59, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4198128A/embodiment-1")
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
