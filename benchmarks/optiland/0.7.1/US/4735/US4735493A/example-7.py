"""Zoom lens, 10 elements, 100 to 172.3 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d18
    1: (62.505, 30.717, 137.911546),
    2: (30.971, 16.61, 168.054758),
    3: (9.146, 8.722, 204.002272),
}


def rows(d8, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (391.799, 10.11, 1.72),  # 1
        (2847.097, 0.35, None),
        (293.242, 4.8, 1.7432),
        (62.658, 27.42, None),
        (-921.594, 4.45, 1.7859),  # 5
        (98.022, 5.7, None),
        (93.31, 17.34, 1.80518),
        (672.809, d8, None),
        (236.97, 13.8, 1.6968),
        (-79.174, 4.83, 1.80518),  # 10
        (-228.707, d11, None),
        (70.678, 30.23, 1.757),
        (INF, 4.31, None),
        (-142.441, 3.54, 1.6223),
        (65.421, 3.65, None),  # 15
        (214.797, 4.1, 1.834),
        (58.808, 14.87, 1.51633),
        (-71.314, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735493A/example-7")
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
