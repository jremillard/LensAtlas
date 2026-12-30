"""Zoom lens, 9 elements, 103.47 to 193 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d6, d9, d15
    1: (5.166, 32.565, 5.851, 96.992824),
    2: (23.766, 13.965, 24.451, 96.969363),
    3: (36.166, 1.565, 36.851, 96.826579),
}


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (92.369, 5.18, 1.641),  # 1
        (-124.044, 2.09, 1.61293),
        (319.244, d3, None),
        (-79.057, 1.8, 1.6825),
        (31.23, 4.0, 1.80518),  # 5
        (76.086, d6, None),
        (116.231, 1.89, 1.74077),
        (30.798, 7.5, 1.697),
        (-82.003, d9, None),
        (65.384, 6.4, 1.6583),  # 10
        (560.402, 9.47, None),
        (-58.027, 3.65, 1.57135),
        (82.065, 4.5, None),
        (-76.837, 4.5, 1.6583),
        (-41.224, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-16")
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
