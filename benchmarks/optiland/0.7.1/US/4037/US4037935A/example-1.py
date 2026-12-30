"""Telephoto lens, 5 elements, 359.5 to 400 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d9
    1: (170.66, 129.0937),
    2: (192.69, 107.0685),
}


def rows(d6, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (269.35, 15.0, 1.43387),  # 1
        (-167.16, 0.57, None),
        (-175.34, 5.0, 1.8061),
        (-582.43, 0.5, None),
        (221.05, 11.0, 1.48749),  # 5
        (-1181.46, d6, None),
        (78.47, 4.0, 1.70154),
        (612.19, 2.5, 1.713),
        (54.91, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4037935A/example-1")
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
