"""Zoom lens, 11 elements, 9.27 to 26.19 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d11, d26
    1: (0.6, 0.8, 16.72, 3.398043),
    2: (9.176, 1.609, 7.335, 3.397762),
    3: (16.02, 0.8, 1.3, 3.397907),
}


def rows(d4, d9, d11, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (24.446, 2.0, 1.84666),  # 1
        (18.5611, 0.67, None),
        (19.6562, 8.0, 1.6968),
        (176.9296, d4, None),
        (28.5775, 0.9, 1.834),  # 5
        (9.4317, 4.3, None),
        (-19.1379, 0.9, 1.6968),
        (21.0, 1.6, 1.69895),
        (38.5204, d9, None),
        (30.6746, 2.4, 1.84666),  # 10
        (-82.4297, d11, None),
        (INF, 2.0, None),
        (20.3769, 5.0385, 1.8061),
        (-33.2123, 0.44, None),
        (-20.3574, 1.0, 1.84666),  # 15
        (-105.5308, 5.4215, None),
        (-219.3635, 1.5, 1.80518),
        (17.914, 0.48, None),
        (25.7928, 3.8, 1.6968),
        (-20.9625, 0.15, None),  # 20
        (15.4959, 3.5, 1.6968),
        (166.0511, 4.1, None),
        (INF, 5.5, 1.51633),
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4969721A/embodiment-4")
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
