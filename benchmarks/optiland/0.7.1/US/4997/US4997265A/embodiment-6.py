"""Reproduction lens, 6 elements, 88.7 mm, f/7.4 to 7.3. Optiland 0.7.1.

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
    1: (1.383, 3.974, 4.386, 0.971, 257.025),
    2: (0.233, 5.124, 5.124, 0.233, 189.4427),
    3: (0.971, 4.386, 3.974, 1.383, 121.8713),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-26.022, 1.861, 1.5927),  # 1
        (23852.746, d2, None),
        (70.647, 5.466, 1.67003),
        (-28.097, d4, None),
        (-19.755, 1.899, 1.53172),  # 5
        (-28.109, 0.341, None),
        (INF, 0.341, None),
        (28.109, 1.899, 1.53172),
        (19.755, d9, None),
        (28.097, 5.466, 1.67003),  # 10
        (-70.647, d11, None),
        (-23852.746, 1.861, 1.5927),
        (26.022, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4997265A/embodiment-6")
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
