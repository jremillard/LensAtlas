"""Endoscope objective, 7 elements, 0.64 to 0.62 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.031  # no value depends on it

POSITIONS = {  # d7, d11, d25
    1: (0.01, 1.18, -0.017525),
    2: (1.41, 0.01, -0.059653),
}


def rows(d7, d11, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (1.044, 0.51, None),
        (INF, 0.4, 1.521),
        (INF, 0.19, None),
        (-1.668, 0.41, 1.84666),  # 5
        (-1.756, 0.1, None),
        (INF, d7, None),
        (INF, 0.02, None),
        (2.07, 0.35, 1.84666),
        (2.0, 0.07, None),  # 10
        (INF, d11, None),
        (INF, 0.2, None),
        (INF, 0.1, None),
        (6.829, 0.5, 1.883),
        (-2.715, 0.31, 1.71999),  # 15
        (-5.63, 0.31, None),
        (2.888, 0.89, 1.72916),
        (-1.087, 0.3, 1.95906),
        (-2.708, 0.32, None),
        (INF, 0.4, 1.523),  # 20
        (INF, 0.02, None),
        (INF, 1.0, 1.51633),
        (INF, 0.0, 1.513),
        (INF, 0.65, 1.5051),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10101575B2/example-7")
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
