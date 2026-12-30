"""Zoom lens, 10 elements, 100 to 186.8 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d18
    1: (58.902, 36.912, 148.875867),
    2: (23.0, 18.781, 193.783933),
    3: (5.886, 9.63, 234.506226),
}


def rows(d8, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (358.929, 10.85, 1.72),  # 1
        (1906.04, 0.39, None),
        (309.12, 5.2, 1.83481),
        (62.268, 25.68, None),
        (-780.765, 4.82, 1.7859),  # 5
        (104.95, 6.18, None),
        (98.51, 15.28, 1.84666),
        (695.002, d8, None),
        (259.565, 19.29, 1.6968),
        (-81.69, 5.22, 1.80518),  # 10
        (-231.213, d11, None),
        (70.148, 21.73, 1.7432),
        (-3587.468, 9.19, None),
        (-125.55, 3.85, 1.60738),
        (77.55, 2.1, None),  # 15
        (247.626, 4.45, 1.834),
        (53.13, 13.6, 1.51633),
        (-69.622, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735493A/example-3")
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
