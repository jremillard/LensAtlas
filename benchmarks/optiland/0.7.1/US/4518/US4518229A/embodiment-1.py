"""Telephoto lens, 10 elements, 262.32 to 295 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # d10, d15, d18
    1: (6.0, 17.752, 96.00407),
    2: (20.034, 3.718, 96.0029),
}


def rows(d10, d15, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (147.089, 16.0, 1.4952),  # 1
        (-627.884, 0.4, None),
        (131.298, 14.0, 1.4952),
        (-624.664, 2.0, None),
        (-553.063, 3.5, 1.74),  # 5
        (308.086, 79.999, None),
        (-89.993, 1.7, 1.66608),
        (-244.956, 3.365, None),
        (625.692, 5.5, 1.5168),
        (-117.957, d10, None),  # 10
        (-2515.849, 5.5, 1.70055),
        (-65.332, 1.5, 1.58913),
        (377.26, 2.0, None),
        (-264.75, 1.059, 1.6779),
        (65.867, d15, None),  # 15
        (370.006, 1.6, 1.64769),
        (78.943, 6.0, 1.60311),
        (-90.781, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4518229A/embodiment-1")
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
print(json.dumps(out))
