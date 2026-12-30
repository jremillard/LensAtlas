"""Camera lens, 11 elements, 8.01 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.4  # no value depends on it

POSITIONS = {  # object distance, d4, d22
    1: (INF, 2.216, 11.505),
    2: (262.07, 1.975, 11.747),
    3: (107.76, 1.65, 12.071),
}


def rows(d4, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (18.157, 0.73, 1.95),  # 1
        (9.576, 3.97, None),
        (-226.633, 2.82, 2.00069),
        (-36.96, d4, None),
        (733.452, 0.7, 1.804),  # 5
        (9.923, 2.66, None),
        (827.747, 7.5, 2.00069),
        (-7.398, 4.97, 1.84666),
        (-118.569, 0.1, None),
        (14.777, 2.73, 1.51633),  # 10
        (-22.375, 1.49, None),
        (INF, 3.12, None),
        (INF, 2.02, None),
        (INF, 1.51, None),
        (-7.247, 2.76, 1.51742),  # 15
        (31.705, 2.42, 1.618),
        (-11.024, 0.1, None),
        (120.757, 0.7, 2.00069),
        (11.681, 2.72, 1.497),
        (-18.537, 0.1, None),  # 20
        (21.757, 1.74, 1.95375),
        (-418.039, d22, None),
        (INF, 0.75, 1.51633),
        (INF, 1.044247, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333867B2/embodiment-4")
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
