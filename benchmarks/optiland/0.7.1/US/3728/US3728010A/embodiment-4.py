"""Zoom lens, 10 elements, 248 to 258 mm, f/11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d16, d18
    1: (1.72, 1.72, 215.0148),
    2: (20.585, 20.585, 201.5864),
}


def rows(d2, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (67.1, 4.63, 1.54625),  # 1
        (75.254, d2, None),
        (85.9, 3.45, 1.53933),
        (69.173, 2.41, None),
        (53.785, 8.94, 1.68641),  # 5
        (-144.61, 2.63, 1.63306),
        (42.326, 2.9, None),
        (59.235, 5.29, 1.61725),
        (88.855, 6.62, None),
        (-88.855, 5.29, 1.61725),  # 10
        (-59.235, 2.9, None),
        (-42.326, 2.63, 1.63306),
        (144.61, 8.94, 1.68641),
        (-53.785, 2.41, None),
        (-69.173, 3.45, 1.53933),  # 15
        (-85.9, d16, None),
        (-75.254, 4.63, 1.54625),
        (-67.1, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3728010A/embodiment-4")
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
