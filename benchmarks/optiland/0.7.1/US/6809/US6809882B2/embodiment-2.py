"""Zoom lens, 9 elements, 2.24 to 4.48 mm, f/1.45 to 1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.11  # no value depends on it

POSITIONS = {  # d8, d9, d19, d21
    1: (8.18, 5.42, 3.45, -0.002199),
    2: (3.59, 3.55, 5.33, -0.006642),
    3: (2.23, 1.67, 7.21, -0.005946),
}


def rows(d8, d9, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (15.08, 1.0, 1.7725),  # 1
        (5.8, 4.35, None),
        (-147.74, 2.0, 1.7725),
        (12.98, 0.83, None),
        (16.72, 2.0, 1.71299),  # 5
        (7.28, 0.97, None),
        (7.53, 2.76, 1.84665),
        (11.53, d8, None),
        (INF, d9, None),
        (15.14, 1.94, 1.804),  # 10
        (-30.23, 0.15, None),
        (7.59, 2.46, 1.62041),
        (29.83, 0.61, None),
        (-20.56, 2.5, 1.84665),
        (7.06, 0.41, None),  # 15
        (20.15, 1.71, 1.62041),
        (-13.54, 0.16, None),
        (10.05, 1.81, 1.69679),
        (-37.76, d19, None),
        (INF, 3.32, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809882B2/embodiment-2")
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
