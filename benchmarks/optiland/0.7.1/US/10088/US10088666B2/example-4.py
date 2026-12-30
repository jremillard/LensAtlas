"""Endoscope zoom objective, 7 elements, 1 to 1.28 mm, f/8.2 to 9.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d12
    1: (1.03, 0.116),
    2: (0.085, 1.062),
}


def rows(d4, d12):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.34, 1.883),  # 1
        (1.876, 0.614, None),
        (-1.361, 0.847, 1.883),
        (-1.636, d4, None),
        (INF, 0.111, None),  # 5
        (1.592, 0.695, 1.883),
        (1.465, 0.315, None),
        (-4.358, 0.434, 1.804),
        (-1.471, 0.131, None),
        (12.713, 0.548, 1.883),  # 10
        (-1.853, 0.255, 1.95906),
        (-14.011, d12, None),
        (2.509, 0.441, 1.72916),
        (4.185, 0.618, None),
        (INF, 0.85, 1.51407),  # 15
        (INF, 0.255, 1.51),
        (INF, 0.05, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10088666B2/example-4")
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
