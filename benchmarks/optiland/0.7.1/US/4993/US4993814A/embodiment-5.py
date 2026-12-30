"""Zoom lens, 6 elements, 13.3 to 25.5 mm, f/2.86 to 3.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.67  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (20.995, 0.01, 9.281846),
    2: (12.627, 2.628, 9.281801),
    3: (2.6, 8.643, 9.280942),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (48.752, 1.6, 1.713),  # 1
        (10.551, 2.7, None),
        (11.175, 2.8, 1.80518),
        (13.124, d4, None),
        (12.695, 3.0, 1.7725),  # 5
        (-32.583, 1.2, None),
        (INF, 2.3, None),
        (-9.351, 3.0, 1.74),
        (11.386, 1.2, None),
        (24.481, 3.9, 1.7725),  # 10
        (-10.83, d11, None),
        (INF, 15.168, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-5")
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
