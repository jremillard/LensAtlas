"""Telephoto lens, 15 elements, 490.5 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (238.679, 15.0, 1.496999),  # 1
    (-610.46, 44.75, None),
    (120.122, 14.0, 1.496999),
    (20634.63, 3.19, None),
    (-413.582, 5.0, 1.815543),  # 5
    (187.061, 18.3, None),
    (119.641, 15.0, 1.43387),
    (-340.174, 0.5, None),
    (60.219, 8.0, 1.51633),
    (50.784, 26.66, None),  # 10
    (553.174, 9.0, 1.846658),
    (-88.877, 3.0, 1.850259),
    (111.984, 61.69, None),
    (218.219, 7.0, 1.725999),
    (-77.067, 2.5, 1.739998),  # 15
    (-269.93, 12.84, None),
    (189.621, 2.0, 1.725999),
    (31.1, 3.5, 1.846659),
    (50.03, 4.02, None),
    (-167.997, 2.0, 1.525416),  # 20
    (87.547, 4.04, None),
    (INF, 6.0, None),
    (91.757, 4.5, 1.548141),
    (-285.197, 5.0, None),
    (83.67, 5.5, 1.595509),  # 25
    (-92.756, 2.0, 1.846659),
    (631.03, 20.0, None),
    (INF, 30.0, None),
    (INF, 2.0, 1.51633),
    (INF, 75.46239, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6115188A/example-12")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
