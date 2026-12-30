"""Zoom lens, 8 elements, 29.02 to 54.85 mm, f/3.8 to 6.6. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (13.17, 3.221138),
    2: (7.55, 13.976757),
    3: (3.4, 28.972967),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (21.639, 2.6, 1.5927),  # 1
        (48.912, 2.8, None),
        (-22.037, 0.8, 1.834),
        (55.905, 3.0, None),
        (23.832, 4.5, 1.8061),  # 5
        (9.95, 4.1, 1.61272),
        (-44.581, 0.1, None),
        (29.104, 2.5, 1.61272),
        (-29.104, d9, None),
        (-39.664, 3.0, 1.54814),  # 10
        (-20.129, 0.5, None),
        (-66.333, 0.8, 1.713),
        (255.812, 6.3, None),
        (-12.297, 1.0, 1.713),
        (-42.017, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381270A/prior-art-2")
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
