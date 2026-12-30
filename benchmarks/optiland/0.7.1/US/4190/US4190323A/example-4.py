"""Zoom lens, 8 elements, 1 to 2.7 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d16
    1: (1.7301, 1.551749),
    2: (0.6192, 2.178858),
    3: (0.1249, 2.932223),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (9.5257, 0.1319, 1.618),  # 1
        (-9.3309, 0.0035, None),
        (5.2263, 0.0416, 1.83481),
        (0.8187, 0.2979, None),
        (17.4902, 0.0486, 1.841),  # 5
        (1.9875, 0.0755, None),
        (1.3272, 0.1492, 1.80518),
        (5.9227, d8, None),
        (1.3969, 0.2376, 1.804),
        (108.5188, 0.0035, None),  # 10
        (0.7779, 0.1249, 1.67),
        (1.8514, 0.0881, None),
        (35.2537, 0.2528, 1.84666),
        (0.6369, 0.0867, None),
        (1.6809, 0.1145, 1.59551),  # 15
        (-1.6579, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4190323A/example-4")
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
