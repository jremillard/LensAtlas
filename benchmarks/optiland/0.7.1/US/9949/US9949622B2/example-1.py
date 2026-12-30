"""Endoscope objective, 9 elements, 0.73 mm, f/3.58 to 3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.037  # no value depends on it

POSITIONS = {  # d7, d9
    1: (0.22, 1.78),
    2: (1.12, 0.88),
}


def rows(d7, d9):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.44, 1.883),  # 1
        (1.277, 0.62, None),
        (INF, 0.66, 1.518),
        (INF, 0.15, None),
        (-3.765, 0.22, 1.883),  # 5
        (1.867, 0.95, 1.84666),
        (-5.648, d7, None),
        (1.479, 0.44, 1.48749),
        (1.634, d9, None),
        (-3.521, 0.9, 1.64769),  # 10
        (-0.998, 0.22, 1.883),
        (-2.573, 0.06, None),
        (INF, 0.0, None),
        (INF, 0.93, 1.48749),
        (-2.659, 0.06, None),  # 15
        (5.794, 0.67, 1.48749),
        (-1.567, 0.33, 1.92286),
        (-2.318, 3.94, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9949622B2/example-1")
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
