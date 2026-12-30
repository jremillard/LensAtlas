"""Projection lens, 12 elements, 34.9 to 67.1 mm, f/8.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d19, d23, d25
    1: (2.2, 8.9, 20.52, -0.0002072132),
    2: (11.57, 4.77, 15.28, 6.80647e-05),
    3: (20.86, 5.8, 4.96, 4.8902e-05),
}


def rows(d7, d19, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 1.8, 1.721),  # 1
        (-20.59, 0.1, None),
        (INF, 1.0, 1.781),
        (44.78, 1.0, None),
        (-13.52, 1.0, 1.717),  # 5
        (-57.41, 0.1, None),
        (INF, d7, None),
        (28.57, 7.2, 1.4931),
        (-28.57, 2.0, None),
        (-18.11, 2.0, 1.8052),  # 10
        (-28.0, 0.2, None),
        (34.78, 7.2, 1.5891),
        (-34.78, 0.2, None),
        (22.12, 4.8, 1.5168),
        (230.5, 1.5, None),  # 15
        (-38.3, 3.1, 1.805),
        (16.3, 3.8, None),
        (49.46, 3.9, 1.6477),
        (-49.46, d19, None),
        (-23.61, 3.3, 1.7725),  # 20
        (40.85, 2.1, None),
        (35.33, 5.1, 1.6195),
        (-62.93, d23, None),
        (INF, 3.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4979806A/example-2")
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
