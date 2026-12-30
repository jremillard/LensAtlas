"""Telephoto lens, 9 elements, 345.38 to 390 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d10, d13, d16
    1: (9.023, 16.119, 136.55),
    2: (20.847, 4.295, 136.5485),
}


def rows(d10, d13, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (171.454, 15.001, 1.4952),  # 1
        (-455.064, 0.54, None),
        (137.385, 15.0, 1.4952),
        (-1415.648, 3.0, None),
        (-662.111, 4.0, 1.721),  # 5
        (272.436, 89.721, None),
        (-103.908, 2.0, 1.6935),
        (-200.975, 2.051, None),
        (-2014.3, 5.0, 1.5168),
        (-127.895, d10, None),  # 10
        (-220.81, 6.0, 1.7557),
        (-61.966, 2.0, 1.61762),
        (70.849, d13, None),
        (INF, 2.0, 1.6727),
        (167.291, 6.5, 1.60311),  # 15
        (-122.822, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4518229A/embodiment-5")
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
