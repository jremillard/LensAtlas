"""Telephoto lens, 10 elements, 266.35 to 295 mm, f/2.9. Optiland 0.7.1.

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
    1: (3.0, 22.0, 103.7088),
    2: (14.76, 10.24, 103.7009),
}


def rows(d10, d15, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (140.872, 16.0, 1.4952),  # 1
        (-447.513, 0.42, None),
        (115.956, 14.5, 1.4952),
        (-701.292, 2.52, None),
        (-474.476, 3.7, 1.6815),  # 5
        (170.954, 78.0, None),
        (-131.706, 2.5, 1.65446),
        (-216.4, 1.35, None),
        (111.332, 4.0, 1.60311),
        (508.815, d10, None),  # 10
        (-1256.8, 6.5, 1.71736),
        (-65.525, 1.85, 1.60311),
        (366.046, 3.15, None),
        (-228.633, 1.7, 1.67),
        (66.759, d15, None),  # 15
        (1084.8, 7.0, 1.60311),
        (-42.017, 1.6, 1.65446),
        (-79.965, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4518229A/embodiment-8")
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
