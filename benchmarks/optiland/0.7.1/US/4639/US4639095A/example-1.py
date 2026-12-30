"""Zoom lens, 10 elements, 77.85 to 192.21 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d19
    1: (1.224, 16.5, 50.181205),
    2: (60.247, 7.477, 50.164949),
    3: (76.309, 1.415, 50.146869),
}


def rows(d4, d9, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (116.88, 2.4, 1.80518),  # 1
        (64.39, 0.5, None),
        (66.42, 8.64, 1.65844),
        (-425.98, d4, None),
        (391.44, 1.45, 1.63854),  # 5
        (64.59, 1.32, None),
        (-52.41, 1.45, 1.6935),
        (28.01, 2.64, 1.84666),
        (75.38, d9, None),
        (198.86, 2.0, 1.6935),  # 10
        (-132.94, 0.15, None),
        (43.64, 6.0, 1.66672),
        (-32.6, 1.5, 1.84666),
        (-217.27, 1.0, None),
        (INF, 27.15, None),  # 15
        (109.56, 2.79, 1.58904),
        (-114.36, 17.35, None),
        (-24.67, 3.39, 1.62299),
        (-44.22, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4639095A/example-1")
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
