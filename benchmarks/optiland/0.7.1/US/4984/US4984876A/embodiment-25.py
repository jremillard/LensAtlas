"""Zoom lens, 8 elements, 24.7 to 10.2 mm, f/1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (14.241, 2.8, 1.8, 2.0, 0.111587),
    2: (6.096, 10.945, 1.179, 2.621, 0.111881),
    3: (1.0, 16.041, 1.6, 2.2, 0.11235),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (26.712, 1.3, 1.84666),  # 1
        (17.301, 1.3, None),
        (18.791, 3.95, 1.713),
        (-236.859, d4, None),
        (-59.993, 1.0, 1.713),  # 5
        (9.509, 1.7, None),
        (9.73, 2.4, 1.84666),
        (11.661, d8, None),
        (INF, d9, None),
        (-383.646, 2.2, 1.7725),  # 10
        (-18.476, 0.1, None),
        (8.892, 3.0, 1.7725),
        (-188.536, 0.5, None),
        (-37.863, 4.1, 1.80518),
        (6.559, 1.2, None),  # 15
        (20.685, 2.8, 1.78831),
        (-23.562, d17, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-25")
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
