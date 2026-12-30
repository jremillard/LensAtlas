"""Zoom lens, 15 elements, 1 to 19.87 mm, f/1.65 to 3.69. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d18, d21, d28
    1: (0.22, 6.68, 0.52, 2.99, 1.091967),
    2: (5.2, 1.7, 2.49, 1.02, 1.088319),
    3: (6.61, 0.29, 0.5, 3.01, 1.080882),
}


def rows(d6, d12, d18, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (17.601, 0.29, 1.846659),  # 1
        (8.134, 0.1, None),
        (9.961, 0.81, 1.603112),
        (-30.879, 0.05, None),
        (5.593, 0.81, 1.603112),  # 5
        (24.342, d6, None),
        (9.547, 0.15, 1.882997),
        (1.497, 0.53, None),
        (-2.051, 0.15, 1.804),
        (5.74, 0.21, None),  # 10
        (5.624, 0.44, 1.846659),
        (-5.624, d12, None),
        (INF, 0.32, None),
        (400.612, 0.64, 1.719995),
        (-4.836, 0.05, None),  # 15
        (6.637, 1.18, 1.719995),
        (-2.477, 0.17, 1.846659),
        (-8.179, d18, None),
        (-3.442, 0.49, 1.846659),
        (-2.129, 0.17, 1.603112),  # 20
        (6.542, d21, None),
        (8.308, 0.69, 1.51633),
        (-4.31, 0.05, None),
        (2.95, 0.15, 1.846659),
        (1.46, 1.08, 1.517417),  # 25
        (-35.689, 0.49, None),
        (INF, 0.91, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5847882A/example-9")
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
