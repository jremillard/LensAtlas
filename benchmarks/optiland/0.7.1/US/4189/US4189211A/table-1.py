"""Wide angle telecentric projection lens, 6 elements, 53.3 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 2470.4  # of the object

ROWS = [  # radius, thickness, index
    (106.07, 10.0, 1.6031),  # 1
    (37.06, 12.0, 1.68893),
    (59.76, 73.86, None),
    (INF, 25.54, None),
    (-23.53, 10.6, 1.68893),  # 5
    (-211.36, 1.11, None),
    (-85.05, 8.5, 1.62014),
    (-32.75, 0.5, None),
    (346.78, 11.8, 1.62014),
    (-66.97, 0.5, None),  # 10
    (119.38, 9.9, 1.52054),
    (-228.92, 5.0, None),
    (INF, 100.0, 1.45846),
    (INF, 4.93, None),
    (INF, 12.5, 1.45846),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4189211A/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
