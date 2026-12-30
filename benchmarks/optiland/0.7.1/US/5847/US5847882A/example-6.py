"""Zoom lens, 15 elements, 1 to 19.89 mm, f/1.85 to 3.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14, d21, d24, d32
    1: (0.22, 6.54, 0.5, 2.56, 1.300593),
    2: (5.05, 1.72, 2.41, 0.64, 1.320869),
    3: (6.41, 0.36, 0.84, 2.22, 1.298344),
}


def rows(d6, d14, d21, d24, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (9.431, 0.3, 1.846659),  # 1
        (5.526, 0.47, None),
        (11.054, 0.67, 1.603112),
        (73.823, 0.05, None),
        (5.258, 1.25, 1.603112),  # 5
        (-53.851, d6, None),
        (313.377, 0.15, 1.882997),
        (1.345, 0.51, None),
        (-3.226, 0.15, 1.834807),
        (8.593, 0.15, None),  # 10
        (3.561, 0.62, 1.846659),
        (-5.519, 0.17, None),
        (-21.441, 0.17, 1.834807),
        (11.42, d14, None),
        (INF, 0.35, None),  # 15
        (12.921, 0.89, 1.51633),
        (-3.641, 0.04, None),
        (4.127, 0.85, 1.603112),
        (-4.391, 0.03, None),
        (-3.946, 0.2, 1.846659),  # 20
        (-16.696, d21, None),
        (-6.0, 0.5, 1.805177),
        (-2.018, 0.11, 1.834807),
        (8.444, d24, None),
        (8.24, 0.75, 1.603112),  # 25
        (-4.299, 0.05, None),
        (3.551, 0.17, 1.846659),
        (1.825, 0.08, None),
        (2.072, 0.75, 1.603112),
        (19.436, 0.5, None),  # 30
        (INF, 1.08, 1.51633),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5847882A/example-6")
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
