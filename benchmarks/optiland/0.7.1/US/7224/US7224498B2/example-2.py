"""Zoom lens for document scanners, 8 elements, 33.373 to 52.505 mm, f/5.51 to 7.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (25.629, 8.546, 15.668),
    2: (2.039, 2.186, 45.591),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-1605.402, 2.5, 1.834),  # 1
        (32.149, 7.28, None),
        (33.069, 3.53, 1.84666),
        (62.382, d4, None),
        (30.379, 4.45, 1.6968),  # 5
        (-151.69, 0.2, None),
        (18.945, 4.13, 1.60311),
        (43.571, 0.64, None),
        (-107.861, 5.85, 1.7211),
        (16.102, 1.38, None),  # 10
        (INF, 1.9, None),
        (23.48, 5.79, 1.48749),
        (-40.624, d13, None),
        (-42.72, 5.0, 1.76182),
        (-29.749, 6.0, None),  # 15
        (-14.663, 2.5, 1.65844),
        (-30.572, 0.0, None),
        (INF, 0.7, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7224498B2/example-2")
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
print(json.dumps(out))
