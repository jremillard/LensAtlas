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
    1: (4.3, 19.095, 22.207, 36.65827),
    2: (18.653, 12.748, 14.202, 51.010186),
    3: (41.603, 2.5, 1.5, 73.958002),
}


def rows(d4, d10, d16, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (62.637, 1.8, 1.80518),  # 1
        (40.681, 1.0, None),
        (41.478, 4.5, 1.708),
        (795.633, d4, None),
        (-33.537, 1.4, 1.744),  # 5
        (62.111, 1.6, None),
        (-87.76, 1.433, 1.5231),
        (106.641, 0.25, None),
        (67.531, 3.5, 1.8075),
        (-43.111, d10, None),  # 10
        (-159.355, 2.5, 1.51728),
        (-44.769, 0.12, None),
        (71.133, 4.8, 1.51728),
        (-29.534, 0.6, None),
        (-28.334, 1.5, 1.84666),  # 15
        (-47.815, d16, None),
        (-190.503, 3.3, 1.67339),
        (-45.43, 1.8, 1.67),
        (51.455, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-10")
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
