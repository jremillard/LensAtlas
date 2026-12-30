"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d23, d27
    1: (1.0, 31.852, 24.932, 3.0, 6.783475),
    2: (19.076, 13.776, 21.747, 6.185, 6.783769),
    3: (31.852, 1.0, 25.234, 2.698, 6.783952),
}


def rows(d6, d11, d18, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (144.0963, 1.5, 1.80518),  # 1
        (55.0145, 0.16, None),
        (56.7336, 7.2, 1.60311),
        (-163.8458, 0.15, None),
        (39.2075, 5.1, 1.60311),  # 5
        (130.5878, d6, None),
        (65.393, 1.0, 1.7725),
        (16.0137, 6.5, None),
        (-20.56, 1.0, 1.6779),
        (24.3845, 3.4, 1.84666),  # 10
        (-243.3111, d11, None),
        (239.6682, 2.4, 1.7725),
        (-104.3267, 1.0, None),
        (INF, 3.0, None),
        (98.7511, 3.2, 1.7725),  # 15
        (-73.8104, 1.3, None),
        (-34.9115, 1.2, 1.84666),
        (-79.1788, d18, None),
        (236.7931, 3.7, 1.7725),
        (-49.2961, 0.15, None),  # 20
        (36.8956, 7.4, 1.6968),
        (-28.4243, 1.2, 1.84666),
        (-740.9855, d23, None),
        (INF, 14.0, 1.51633),
        (INF, 1.0, None),  # 25
        (INF, 6.0, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-4")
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
