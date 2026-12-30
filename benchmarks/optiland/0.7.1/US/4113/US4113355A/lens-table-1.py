"""Zoom lens, 12 elements, 9.201 to 43.729 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d22
    1: (1.3779, 22.6494, 16.6646, 9.371288),
    2: (15.5379, 16.154, 9.0, 9.371288),
    3: (22.0333, 1.994, 16.6646, 9.371308),
}


def rows(d5, d10, d12, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (96.11, 1.4, 1.80518),  # 1
        (39.46, 7.3, 1.58913),
        (-112.5, 0.1, None),
        (30.84, 4.5, 1.58913),
        (109.18112, d5, None),  # 5
        (304.2, 0.9, 1.62299),
        (13.14, 2.7, None),
        (-18.72, 0.9, 1.6935),
        (14.88, 2.5, 1.80518),
        (195.66025, d10, None),  # 10
        (74.09, 1.7, 1.58913),
        (-39.75386, d12, None),
        (13.2, 3.3, 1.6935),
        (88.5, 1.5, None),
        (-20.0, 4.9, 1.80518),  # 15
        (33.0, 3.7, None),
        (480.0, 3.2, 1.6935),
        (-19.1, 0.1, None),
        (18.4, 3.2, 1.6935),
        (-38.6, 3.3, None),  # 20
        (-13.9, 0.8, 1.78472),
        (-33.89101, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4113355A/lens-table-1")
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
