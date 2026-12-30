"""Telephoto lens, 8 elements, 272.46 to 295 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # d8, d11, d14
    1: (9.865, 22.0, 106.0776),
    2: (24.863, 7.002, 106.0769),
}


def rows(d8, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (222.194, 16.0, 1.4952),  # 1
        (-320.887, 0.4, None),
        (128.803, 14.0, 1.4952),
        (-2696.071, 3.0, None),
        (-578.325, 3.5, 1.7569),  # 5
        (460.984, 85.0, None),
        (-95.481, 3.0, 1.58913),
        (-92.114, d8, None),
        (-130.493, 5.5, 1.7557),
        (-56.477, 1.5, 1.62374),  # 10
        (66.441, d11, None),
        (428.73, 1.6, 1.651),
        (102.264, 6.0, 1.60311),
        (-80.683, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4518229A/embodiment-7")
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
