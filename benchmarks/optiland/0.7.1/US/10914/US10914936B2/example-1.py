"""Endoscope objective, 9 elements, 1 mm, f/3.58, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d9
    1: (0.47, 1.43),
    2: (1.2, 0.7),
}


def rows(d7, d9):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.49, 1.88815),  # 1
        (1.812, 0.79, None),
        (INF, 0.84, 1.523),
        (INF, 0.34, None),
        (-4.881, 0.56, 1.88815),  # 5
        (1.866, 2.13, 1.85504),
        (77.332, d7, None),
        (2.01, 0.81, 1.48915),
        (2.149, d9, None),
        (3.354, 1.13, 1.65222),  # 10
        (-1.665, 0.32, 2.01169),
        (-9.987, 0.04, None),
        (INF, 0.56, None),
        (512.363, 0.95, 1.70442),
        (-3.552, 0.36, None),  # 15
        (9.128, 0.94, 1.48915),
        (-2.18, 0.39, 1.93429),
        (-4.093, 4.59, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10914936B2/example-1")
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
