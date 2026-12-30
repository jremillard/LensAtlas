"""Camera lens, 9 elements, 25 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d14
    1: (INF, 2.5),
    2: (247.7, 5.36268),
    3: (122.98, 8.22537),
}


def rows(d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (124.713, 1.4, 1.62004),  # 1
        (18.531, 5.11, None),
        (27.57, 4.43, 1.83481),
        (-49.616, 0.2, None),
        (18.49, 4.08, 1.83481),  # 5
        (28.936, 1.98, None),
        (-150.973, 1.25, 1.62004),
        (13.827, 4.0, None),
        (INF, 2.66, None),
        (-31.113, 4.24, 1.80518),  # 10
        (25.503, 6.93, 1.804),
        (-25.503, 0.2, None),
        (37.602, 3.34, 1.804),
        (-129.435, d14, None),
        (70.773, 1.25, 1.64769),  # 15
        (18.143, 0.6, None),
        (22.865, 3.37, 1.804),
        (156.172, 12.57, None),
        (INF, 0.75, 1.51633),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9690072B2/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
