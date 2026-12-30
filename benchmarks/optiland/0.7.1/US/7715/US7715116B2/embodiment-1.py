"""Telephoto lens, 8 elements, 291.01 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d12, d14
    1: (11.28, 74.74, 53.918978),
    2: (12.3, 73.72, 53.919008),
    3: (25.07, 60.95, 53.909388),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (161.225, 8.31, 1.48749),  # 1
        (-1623.208, 0.5, None),
        (74.138, 12.0, 1.43875),
        (2644.674, 2.71, None),
        (INF, 3.5, 1.80651),  # 5
        (220.986, 42.49, None),
        (56.983, 2.5, 1.74851),
        (31.982, 9.24, 1.497),
        (515.563, d9, None),
        (-428.107, 5.98, 1.82952),  # 10
        (-75.095, 2.57, 1.578),
        (35.98, d12, None),
        (-80.226, 5.39, 1.62586),
        (-55.206, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715116B2/embodiment-1")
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
print(json.dumps(out))
