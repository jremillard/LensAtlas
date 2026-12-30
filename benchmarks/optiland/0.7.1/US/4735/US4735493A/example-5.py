"""Zoom lens, 11 elements, 100 to 171.6 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d8, d11, d19
    1: (52.255, 37.835, 140.681204),
    2: (23.649, 21.344, 172.432962),
    3: (5.023, 12.439, 208.182733),
}


def rows(d8, d11, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (406.769, 9.26, 1.7432),  # 1
        (3091.088, 0.35, None),
        (286.126, 4.78, 1.7432),
        (59.1, 23.54, None),
        (-800.463, 4.43, 1.7859),  # 5
        (98.071, 6.96, None),
        (92.711, 14.78, 1.80518),
        (615.865, d8, None),
        (250.119, 17.7, 1.6968),
        (-81.21, 4.8, 1.80518),  # 10
        (-211.702, d11, None),
        (65.098, 23.01, 1.744),
        (-383.188, 3.97, 1.80518),
        (6749.95, 4.34, None),
        (-125.702, 3.54, 1.60738),  # 15
        (67.5, 2.02, None),
        (226.509, 4.09, 1.834),
        (52.444, 13.03, 1.51633),
        (-65.654, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735493A/example-5")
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
