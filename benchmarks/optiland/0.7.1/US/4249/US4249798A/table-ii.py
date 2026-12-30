"""Zoom lens, 8 elements, 1 to 2 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d12, d16
    1: (2.12, 0.19, 0.91, 0.6379828),
    2: (1.45, 0.2, 1.57, 0.6205041),
    3: (0.99, 0.23, 2.01, 0.5951368),
}


def rows(d4, d8, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (3.93, 0.1, 1.673),  # 1
        (-4.69, 0.004, None),
        (-7.19, 0.07, 1.62),
        (0.89, d4, None),
        (0.92, 0.16, 1.639),  # 5
        (-19.68, 0.08, None),
        (1.22, 0.13, 1.63),
        (-19.14, d8, None),
        (-1.62, 0.04, 1.673),
        (0.39, 0.01, None),  # 10
        (0.43, 0.08, 1.658),
        (1.18, d12, None),
        (23.63, 0.04, 1.689),
        (-6.81, 0.004, None),
        (0.92, 0.09, 1.713),  # 15
        (3.03, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249798A/table-ii")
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
