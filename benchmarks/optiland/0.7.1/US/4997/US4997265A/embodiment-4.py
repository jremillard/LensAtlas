"""Reproduction lens, 6 elements, 88.8 mm, f/7.3. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6, d7, d9, d11, d13
    1: (1.434, 0.472, 2.029, 2.054, 0.55, 1.715, 257.4025),
    2: (0.14, 0.752, 3.235, 3.235, 0.752, 0.14, 191.2014),
    3: (1.715, 0.55, 2.054, 2.029, 0.472, 1.434, 125.0001),
}


def rows(d2, d4, d6, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-27.199, 3.57, 1.834),  # 1
        (-66.222, d2, None),
        (-3061.571, 5.122, 1.7432),
        (-22.497, d4, None),
        (-20.82, 1.86, 1.56732),  # 5
        (-41.251, d6, None),
        (INF, d7, None),
        (41.241, 1.86, 1.56732),
        (20.82, d9, None),
        (22.497, 5.122, 1.7432),  # 10
        (3061.571, d11, None),
        (66.222, 3.57, 1.834),
        (27.199, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4997265A/embodiment-4")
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
