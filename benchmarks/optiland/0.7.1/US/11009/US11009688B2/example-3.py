"""Lens for inspection cameras, 35 mm f/2, example 3. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (53.872, 4.5, 1.59522),  # 1
    (-68.277, 0.3, None),
    (14.752, 2.38, 1.7859),
    (26.491, 0.68, None),
    (18.377, 1.2, 1.51823),  # 5
    (9.327, 3.51, None),
    (INF, 3.17, None),
    (-14.743, 4.5, 1.71736),
    (19.133, 5.07, 1.713),
    (-19.192, 0.3, None),  # 10
    (31.669, 2.16, 1.83481),
    (-120.942, 2.0, None),
    (63.546, 1.2, 1.8),
    (10.839, 3.85, None),
    (-10.338, 3.51, 1.713),  # 15
    (-15.015, 0.3, None),
    (31.719, 3.89, 1.83481),
    (-29.302, 14.33, None),
    (INF, 0.75, 1.51633),
    (INF, 0.9968715, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009688B2/example-3")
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
out["f1"] = None  # this program cannot calculate it
print(json.dumps(out))
