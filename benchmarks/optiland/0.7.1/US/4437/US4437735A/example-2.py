"""Wide-angle lens, 13 elements, 100 mm, f/2. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (235.42, 24.39, 1.58913),  # 1
    (528.43, 0.73, None),
    (157.25, 7.8, 1.713),
    (71.55, 30.6, None),
    (176.04, 5.85, 1.713),  # 5
    (73.06, 19.08, None),
    (291.49, 16.1, 1.8061),
    (-1122.11, 4.88, None),
    (263.22, 4.88, 1.70154),
    (82.23, 19.88, None),  # 10
    (162.32, 17.07, 1.71736),
    (-866.09, 42.61, 1.51118),
    (-92.68, 10.73, None),
    (1474.59, 48.78, 1.7),
    (-75.14, 4.88, 1.71736),  # 15
    (206.32, 9.61, None),
    (-192.25, 4.88, 1.834),
    (170.73, 31.71, 1.51633),
    (-122.6, 0.73, None),
    (950.78, 21.46, 1.713),  # 20
    (-210.78, 0.73, None),
    (-5543.96, 21.95, 1.713),
    (-228.12, 178.061087, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4437735A/example-2")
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
