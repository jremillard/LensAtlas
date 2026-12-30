"""Zoom lens, 8 elements, 68.2 to 36 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (1.6, 65.155681),
    2: (38.37, 44.840045),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (344.26, 3.6, 1.7495),  # 1
        (-194.18, 0.1, None),
        (-1688.9, 2.0, 1.7495),
        (25.85, 11.04, None),
        (30.41, 3.0, 1.8052),  # 5
        (39.77, d6, None),
        (41.7, 2.6, 1.6214),
        (112.3, 0.1, None),
        (33.86, 3.5, 1.6214),
        (139.33, 0.1, None),  # 10
        (26.46, 3.5, 1.6214),
        (84.2, 4.63, None),
        (-141.36, 2.2, 1.8052),
        (19.63, 4.0, None),
        (102.37, 3.0, 1.683),  # 15
        (-38.27, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4198128A/embodiment-2")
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
