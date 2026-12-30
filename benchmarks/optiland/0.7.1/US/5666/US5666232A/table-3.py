"""Zoom lens, 8 elements, 142.1 to 195.04 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d17
    1: (41.31, 3.0, 158.101507),
    2: (19.45, 8.14, 158.094233),
    3: (0.78, 14.16, 158.108761),
}


def rows(d6, d12, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (82.501, 1.8, 1.49),  # 1
        (56.408, 20.03, None),
        (-143.662, 1.8, 1.73421),
        (745.351, 0.2, None),
        (195.997, 4.95, 1.805),  # 5
        (477.592, d6, None),
        (101.692, 8.23, 1.75398),
        (-510.424, 16.08, None),
        (109.274, 6.74, 1.7434),
        (-96.595, 0.2, None),  # 10
        (-91.329, 4.7, 1.805),
        (-439.381, d12, None),
        (INF, 3.0, None),
        (-64.342, 1.8, 1.70618),
        (109.036, 5.53, None),  # 15
        (-112.221, 5.33, 1.805),
        (-48.005, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666232A/table-3")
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
