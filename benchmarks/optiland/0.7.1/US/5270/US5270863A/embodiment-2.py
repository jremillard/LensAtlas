"""Zoom lens, 6 elements, 10 to 20 mm, f/5 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (9.43, 5.328, 5.478, 1.160832),
    2: (5.226, 7.362, 7.648, 1.161249),
    3: (1.0, 5.281, 13.985, 1.16158),
}


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (154.4524, 1.0, 1.7725),  # 1
        (6.9847, 3.1376, None),
        (9.6056, 1.9, 1.80518),
        (13.8184, d4, None),
        (INF, 0.2, None),  # 5
        (16.2959, 1.6, 1.79952),
        (-16.3073, 0.2, None),
        (7.1803, 2.0082, 1.57309),
        (-10.5937, 3.1891, 1.80518),
        (5.2586, d10, None),  # 10
        (28.3967, 1.9, 1.56732),
        (-24.1392, d12, None),
        (INF, 0.6, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270863A/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
