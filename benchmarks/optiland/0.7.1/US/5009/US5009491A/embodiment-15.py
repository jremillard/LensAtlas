"""Zoom lens, 10 elements, 10.25 to 29.3 mm, f/1.03 to 1.71. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d19
    1: (34.205, 1.5, 0.3107458),
    2: (16.57, 9.173, 0.3106642),
    3: (2.3, 26.92, 0.3109574),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-72.482, 1.3, 1.713),  # 1
        (16.968, 3.1, 1.80518),
        (35.17, d3, None),
        (208.232, 1.1, 1.80518),
        (21.763, 4.9, 1.713),  # 5
        (-67.815, 0.1, None),
        (35.079, 3.6, 1.713),
        (-81.379, d8, None),
        (INF, 1.5, None),
        (12.035, 5.1, 1.805),  # 10
        (16.931, 2.6, None),
        (-100.925, 1.6, 1.7569),
        (9.117, 2.5, None),
        (-73.924, 1.9, 1.713),
        (-17.538, 0.1, None),  # 15
        (22.464, 2.6, 1.713),
        (-28.083, 1.5, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-15")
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
