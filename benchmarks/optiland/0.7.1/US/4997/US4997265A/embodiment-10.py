"""Reproduction lens, 6 elements, 169 mm, f/6. Optiland 0.7.1.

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
    1: (3.886, 9.475, 10.704, 2.657, 485.1816),
    2: (0.5, 12.861, 12.861, 0.5, 354.2441),
    3: (2.657, 10.704, 9.475, 3.886, 226.5556),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-60.832, 3.0, 1.53172),  # 1
        (1805.172, d2, None),
        (152.751, 10.23, 1.713),
        (-72.12, d4, None),
        (-47.409, 7.909, 1.7552),  # 5
        (-63.844, 0.5, None),
        (INF, 0.5, None),
        (63.844, 7.909, 1.7552),
        (47.409, d9, None),
        (72.12, 10.23, 1.713),  # 10
        (-152.751, d11, None),
        (-1805.172, 3.0, 1.53172),
        (60.832, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4997265A/embodiment-10")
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
