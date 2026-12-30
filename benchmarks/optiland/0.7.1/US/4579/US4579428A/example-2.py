"""Zoom lens, 8 elements, 36 to 68 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15
    1: (38.962, 44.21525),
    2: (16.732, 53.03568),
    3: (0.557, 65.15851),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (54.394, 2.2, 1.7495),  # 1
        (25.901, 8.01, None),
        (305.774, 2.5, 1.6968),
        (40.949, 3.66, None),
        (36.35, 3.85, 1.76182),  # 5
        (98.974, d6, None),
        (41.399, 4.45, 1.6968),
        (-82.687, 1.1, 1.72825),
        (-143.791, 0.2, None),
        (25.646, 3.97, 1.6779),  # 10
        (87.287, 4.46, None),
        (-86.306, 3.43, 1.74),
        (20.136, 6.19, None),
        (172.589, 4.35, 1.53172),
        (-28.518, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4579428A/example-2")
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
