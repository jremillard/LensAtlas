"""Zoom lens, 10 elements, 10.3 to 29.4 mm, f/1.23 to 2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.52  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (32.398, 1.5, 0.08280895),
    2: (16.003, 9.246, 0.08285968),
    3: (2.5, 27.457, 0.0826245),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-78.668, 1.3, 1.713),  # 1
        (16.478, 3.0, 1.80518),
        (32.653, d3, None),
        (244.395, 1.1, 1.80518),
        (21.277, 3.8, 1.713),  # 5
        (-71.815, 0.1, None),
        (33.45, 3.0, 1.713),
        (-73.387, d8, None),
        (INF, 1.5, None),
        (11.799, 4.0, 1.805),  # 10
        (18.578, 3.0, None),
        (-115.597, 1.7, 1.7569),
        (9.136, 2.6, None),
        (-81.329, 1.9, 1.713),
        (-17.643, 0.1, None),  # 15
        (21.429, 2.4, 1.713),
        (-38.193, 2.0, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-13")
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
