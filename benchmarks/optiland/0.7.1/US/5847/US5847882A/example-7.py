"""Zoom lens, 15 elements, 1 to 19.73 mm, f/1.85 to 3.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d30
    1: (0.22, 6.54, 0.49, 2.4, 1.773378),
    2: (4.81, 1.96, 1.99, 0.9, 1.748588),
    3: (6.1, 0.66, 0.96, 1.92, 1.790278),
}


def rows(d5, d13, d19, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (13.356, 0.3, 1.846659),  # 1
        (6.662, 1.03, 1.603112),
        (-54.071, 0.05, None),
        (5.947, 0.75, 1.696797),
        (16.445, d5, None),  # 5
        (50.069, 0.15, 1.882997),
        (1.413, 0.55, None),
        (-3.031, 0.15, 1.804),
        (5.669, 0.23, None),
        (4.087, 0.5, 1.846659),  # 10
        (-5.071, 0.05, None),
        (-6.109, 0.2, 1.772499),
        (439.693, d13, None),
        (INF, 0.48, None),
        (33.345, 0.72, 1.583126),  # 15
        (-3.95, 0.04, None),
        (4.765, 0.99, 1.696797),
        (-2.817, 0.2, 1.846659),
        (-12.811, d19, None),
        (-4.773, 0.17, 1.712995),  # 20
        (2.392, 0.45, 1.846659),
        (4.652, d22, None),
        (16.777, 0.74, 1.583126),
        (-4.722, 0.05, None),
        (10.243, 0.17, 1.805181),  # 25
        (2.56, 0.09, None),
        (3.559, 0.74, 1.696797),
        (-4.763, 0.5, None),
        (INF, 1.08, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5847882A/example-7")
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
