"""Zoom lens, 10 elements, 82 to 196 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d14, d18
    1: (2.1562, 4.1898, 24.9438, 22.0952, 43.0664),
    2: (23.7506, 2.719, 14.675, 12.2404, 64.6608),
    3: (39.4991, 8.8577, 2.8315, 2.1968, 80.4093),
}


def rows(d4, d7, d9, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (53.631, 2.2, 1.86074),  # 1
        (39.941, 0.5, None),
        (42.0, 6.0, 1.5186),
        (-253.597, d4, None),
        (-46.982, 1.5, 1.67003),  # 5
        (37.449, 3.0, 1.7552),
        (-154.003, d7, None),
        (-250.166, 2.0, 1.78797),
        (78.415, d9, None),
        (152.812, 3.0, 1.58267),  # 10
        (-37.057, 0.2, None),
        (50.036, 4.5, 1.56384),
        (-31.136, 1.7, 1.80458),
        (-354.68, d14, None),
        (-488.183, 3.0, 1.7847),  # 15
        (-46.681, 2.07, None),
        (-50.713, 1.5, 1.6935),
        (35.916, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5502594A/embodiment-1")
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
