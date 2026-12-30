"""Zoom lens, 8 elements, 1 to 2.78 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (4.01, 0.19, 1.25, 0.9442874),
    2: (2.62, 0.09, 2.74, 0.9598295),
    3: (1.54, 0.19, 3.72, 1.009935),
}


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-41.35, 0.12, 1.785),  # 1
        (-4.17, 0.01, None),
        (-5.88, 0.09, 1.658),
        (1.47, d4, None),
        (2.09, 0.11, 1.697),  # 5
        (INF, 0.01, None),
        (1.24, 0.16, 1.697),
        (-4.08, 0.05, 1.785),
        (4.08, d9, None),
        (1.56, 0.05, 1.518),  # 10
        (0.71, d11, None),
        (3.32, 0.22, 1.697),
        (-1.64, 0.06, None),
        (-1.43, 0.09, 1.785),
        (-3.65, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249798A/table-i")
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
