"""Zoom lens, 15 elements, 12.42 to 69.46 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d13, d33
    1: (1.353, 28.431, 2.797, 2.383251),
    2: (17.74, 8.774, 6.067, 2.383051),
    3: (27.135, 4.242, 1.203, 2.384338),
}


def rows(d6, d11, d13, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (163.4077, 1.5, 1.78472),  # 1
        (48.4737, 1.0, None),
        (49.3624, 9.3, 1.62041),
        (-111.7425, 0.1, None),
        (36.1884, 6.4, 1.6968),  # 5
        (82.5047, d6, None),
        (97.862, 1.0, 1.6968),
        (15.26, 4.5, None),
        (-21.833, 1.0, 1.7725),
        (20.759, 4.5, 1.84666),  # 10
        (-299.975, d11, None),
        (-31.021, 1.5, 1.62041),
        (INF, d13, None),
        (-217.555, 3.0, 1.49216),
        (-29.1151, 0.1, None),  # 15
        (114.5486, 4.0, 1.497),
        (-42.1253, 4.0, None),
        (19.1046, 6.2, 1.6968),
        (327.6174, 0.1, None),
        (16.045, 4.0, 1.49216),  # 20
        (32.1306, 1.47, None),
        (-218.0205, 2.09, 1.80518),
        (13.4794, 6.58, None),
        (17.3486, 4.08, 1.80518),
        (10.733, 4.97, None),  # 25
        (15.5448, 4.0, 1.62041),
        (70.52, 2.34, None),
        (15.5188, 3.7, 1.62041),
        (283.9027, 0.26, None),
        (INF, 3.1, 1.51633),  # 30
        (INF, 0.05, None),
        (INF, 3.4, 1.45875),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4572620A/embodiment-2")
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
