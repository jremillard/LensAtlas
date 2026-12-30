"""Camera lens, 8 elements, 90.5 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (111.405, 5.87, 1.51633),  # 1
    (1634.497, 0.2, None),
    (77.01, 3.0, 1.60311),
    (28.269, 15.9, None),
    (113.065, 2.5, 1.60311),  # 5
    (22.583, 9.08, 1.64769),
    (40.68, 25.48, None),
    (INF, 10.0, None),
    (55.656, 6.24, 1.51633),
    (244.093, 16.09, None),  # 10
    (-137.776, 2.2, 1.834),
    (60.626, 10.79, 1.51633),
    (-49.064, 0.2, None),
    (286.7, 6.32, 1.51633),
    (-86.375, 185.316211, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303088A/example-6")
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
