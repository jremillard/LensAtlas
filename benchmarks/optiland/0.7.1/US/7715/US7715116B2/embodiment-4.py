"""Telephoto lens, 8 elements, 291 mm, f/4.12. Optiland 0.7.1.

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
    1: (11.49, 73.59, 54.954781),
    2: (12.51, 72.57, 54.954903),
    3: (25.3, 59.78, 54.943554),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (163.788, 8.21, 1.48749),  # 1
        (-1820.141, 0.5, None),
        (74.742, 12.0, 1.43875),
        (3555.257, 2.65, None),
        (INF, 3.5, 1.8044),  # 5
        (220.063, 42.42, None),
        (56.85, 2.5, 1.744),
        (32.121, 10.0, 1.497),
        (505.628, d9, None),
        (-427.554, 6.0, 1.80518),  # 10
        (-72.989, 2.2, 1.57135),
        (36.096, d12, None),
        (-78.673, 5.21, 1.60562),
        (-54.918, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715116B2/embodiment-4")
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
