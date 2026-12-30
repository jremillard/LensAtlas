"""Zoom lens, 12 elements, 8.2 to 46.8 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d11, d13, d28
    1: (1.5, 26.45, 1.24, 5.897179),
    2: (20.43, 3.52, 5.25, 5.89459),
    3: (25.0, 3.5, 0.7, 5.895466),
}


def rows(d5, d11, d13, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (106.783, 1.5, 1.80518),  # 1
        (40.249, 7.65, 1.60311),
        (-177.604, 0.1, None),
        (32.01, 5.32, 1.6968),
        (98.446, d5, None),  # 5
        (-407.26, 1.0, 1.7725),
        (10.496, 3.8, None),
        (-40.111, 1.0, 1.6516),
        (25.806, 0.1, None),
        (17.639, 2.51, 1.84666),  # 10
        (70.991, d11, None),
        (-25.926, 1.0, 1.48749),
        (-672.59, d13, None),
        (61.746, 3.44, 1.6968),
        (-21.022, 0.1, None),  # 15
        (15.532, 3.34, 1.7725),
        (-301.571, 0.68, None),
        (-38.376, 1.0, 1.80518),
        (42.543, 1.23, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.4, None),
        (INF, 7.45, None),
        (20.574, 2.07, 1.84666),
        (8.254, 1.13, None),
        (10.629, 3.37, 1.6968),  # 25
        (-24.833, 0.5, None),
        (INF, 4.7, 1.49782),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5221995A/example-2")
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
