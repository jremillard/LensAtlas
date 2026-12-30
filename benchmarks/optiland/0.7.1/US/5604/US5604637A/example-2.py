"""Zoom lens, 12 elements, 33.5 to 94.06 mm, f/4.21 to 7.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d22
    1: (84.91, 7.55, 47.42937),
    2: (42.84, 25.6, 43.92085),
    3: (23.37, 43.13, 39.13453),
    4: (1.98, 86.64, 21.42893),
}


def rows(d10, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 6.6, 1.48749),  # 1
        (-231.73, 4.7, None),
        (212.97, 4.0, 1.48749),
        (49.84, 3.89, None),
        (105.52, 4.0, 1.48749),  # 5
        (42.92, 6.49, None),
        (541.6, 4.0, 1.48749),
        (42.92, 14.85, None),
        (55.28, 5.42, 1.71736),
        (105.92, d10, None),  # 10
        (89.88, 2.93, 1.804),
        (34.44, 8.91, 1.62014),
        (-929.99, 0.2, None),
        (46.96, 16.09, 1.62014),
        (-60.1, 26.93, 1.6134),  # 15
        (16.98, 5.12, 1.518),
        (167.81, 2.15, None),
        (-563.86, 2.94, 1.606),
        (-71.01, 1.0, None),
        (INF, d20, None),  # 20
        (-51.04, 4.46, 1.72825),
        (-51.04, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5604637A/example-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
