"""Zoom lens, 6 elements, 13.2 to 25.7 mm, f/2.86 to 3.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.66  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (18.919, 0.5, 8.427225),
    2: (11.006, 2.866, 8.425859),
    3: (1.7, 8.282, 8.423513),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (75.425, 1.4, 1.713),  # 1
        (11.596, 2.5, None),
        (12.059, 3.0, 1.80518),
        (14.575, d4, None),
        (11.785, 2.9, 1.78831),  # 5
        (-34.242, 1.5, None),
        (-12.257, 2.2, 1.74),
        (12.172, 1.1, None),
        (33.407, 2.7, 1.78831),
        (-12.467, 1.0, None),  # 10
        (INF, d11, None),
        (INF, 15.168, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-6")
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
