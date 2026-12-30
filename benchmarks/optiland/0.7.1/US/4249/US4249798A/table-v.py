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
    1: (3.49, 0.1, 1.28, 0.9409072),
    2: (2.27, 0.09, 2.51, 0.9426856),
    3: (1.31, 0.15, 3.42, 0.9186354),
}


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (38.2, 0.12, 1.785),  # 1
        (-3.95, 0.01, None),
        (-5.32, 0.09, 1.673),
        (1.23, d4, None),
        (1.8, 0.11, 1.697),  # 5
        (-8.2, 0.01, None),
        (1.02, 0.16, 1.697),
        (-2.65, 0.05, 1.785),
        (11.37, d9, None),
        (17.91, 0.05, 1.551),  # 10
        (0.63, d11, None),
        (3.63, 0.22, 1.697),
        (-1.73, 0.02, None),
        (-1.46, 0.09, 1.785),
        (-2.7, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249798A/table-v")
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
