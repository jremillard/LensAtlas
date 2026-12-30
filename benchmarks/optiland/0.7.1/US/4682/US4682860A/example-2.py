"""Zoom lens, 7 elements, 40 to 60 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (14.947, 6.132473),
    2: (1.17, 35.77111),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (25.329, 2.794, 1.74077),  # 1
        (145.604, 3.979, None),
        (-20.508, 1.077, 1.80518),
        (49.823, 1.79, None),
        (-93.361, 2.778, 1.60311),  # 5
        (-18.242, 2.0, None),
        (66.586, 3.785, 1.60311),
        (-29.556, d8, None),
        (-35.998, 2.387, 1.78472),
        (-24.588, 2.161, None),  # 10
        (-37.578, 1.445, 1.60311),
        (-429.751, 6.191, None),
        (-18.269, 1.615, 1.70154),
        (-32.578, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682860A/example-2")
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
