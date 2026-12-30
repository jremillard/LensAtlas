"""Zoom lens, 6 elements, 1 to 3 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.051  # no value depends on it

POSITIONS = {  # d4, d8, d10, d12
    1: (3.3, 0.13, 1.0, 0.6531046),
    2: (2.2, 0.12, 2.11, 0.6535477),
    3: (1.25, 0.14, 3.04, 0.7808875),
}


def rows(d4, d8, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (7.53, 0.13, 1.806),  # 1
        (-4.26, 0.005, None),
        (-4.57, 0.09, 1.697),
        (1.22, d4, None),
        (1.26, 0.24, 1.71),  # 5
        (-4.37, 0.005, None),
        (0.74, 0.2, 1.708),
        (2.28, d8, None),
        (-68.34, 0.05, 1.805),
        (0.51, d10, None),  # 10
        (1.49, 0.16, 1.603),
        (-8.3, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249798A/table-vii")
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
