"""Endoscope objective, 9 elements, 0.72 mm, f/3.58 to 3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.036  # no value depends on it

POSITIONS = {  # d7, d9
    1: (0.26, 1.08),
    2: (0.79, 0.55),
}


def rows(d7, d9):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.41, 1.883),  # 1
        (1.187, 0.52, None),
        (INF, 0.6, 1.518),
        (INF, 0.13, None),
        (-10.716, 0.42, 1.883),  # 5
        (1.435, 0.79, 1.84666),
        (-25.907, d7, None),
        (1.28, 0.52, 1.48749),
        (1.504, d9, None),
        (-6.016, 0.91, 1.64769),  # 10
        (-0.915, 0.31, 1.883),
        (-3.148, 0.06, None),
        (INF, 0.0, None),
        (43.657, 1.0, 1.48749),
        (-2.302, 0.03, None),  # 15
        (3.834, 0.91, 1.48749),
        (-1.454, 0.31, 1.92286),
        (-2.191, 3.22, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9949622B2/example-3")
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
