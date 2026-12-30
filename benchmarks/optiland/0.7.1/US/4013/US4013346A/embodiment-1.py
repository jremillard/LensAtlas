"""Reproduction lens, 8 elements, 100 mm, f/3.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (128.258, 6.48, 1.6385),  # 1
    (377.42, 0.648, None),
    (38.492, 7.776, 1.6385),
    (100.624, 0.648, None),
    (37.705, 5.832, 1.6385),  # 5
    (53.286, 0.194, None),
    (35.748, 4.536, 1.5688),
    (77.632, 2.592, 1.783),
    (19.134, 23.328, None),
    (-17.102, 2.592, 1.74),  # 10
    (-31.184, 0.324, None),
    (-43.917, 6.48, 1.651),
    (-24.847, 0.194, None),
    (-78.162, 7.77, 1.651),
    (-37.016, 48.438836, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4013346A/embodiment-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
