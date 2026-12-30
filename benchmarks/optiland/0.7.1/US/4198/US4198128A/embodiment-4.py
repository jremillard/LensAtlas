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

POSITIONS = {  # d6, d15
    1: (0.86, 62.831765),
    2: (40.18, 43.918467),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (232.06, 4.0, 1.5213),  # 1
        (-158.28, 0.1, None),
        (-1654.7, 2.0, 1.744),
        (25.76, 9.0, None),
        (30.78, 3.5, 1.8052),  # 5
        (43.5, d6, None),
        (38.0, 4.7, 1.6214),
        (-76.43, 1.5, 1.74),
        (-226.23, 0.1, None),
        (25.64, 3.3, 1.72),  # 10
        (79.92, 5.63, None),
        (-79.17, 2.57, 1.7006),
        (20.89, 3.0, None),
        (217.61, 3.5, 1.744),
        (-36.24, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4198128A/embodiment-4")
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
