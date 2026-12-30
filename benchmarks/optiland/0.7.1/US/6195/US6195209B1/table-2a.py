"""Projection lens with small lateral color for a small panel, 12 mm, F/5, table 2A. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.6  # no value depends on it
DISTANCE = 497.445  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00018743, -1.0081e-06, 1.1545e-09, 1.136e-11, -4.0909e-14, 4.4384e-17),
    2: (-0.1644, 0.00017734, 1.38e-06, -9.4574e-09, -1.9479e-10, -8.2983e-13, 3.1606e-14),
    13: (0.0, 2.2974e-05, -9.6651e-09, 4.4534e-10, -9.3065e-13, -8.7352e-15, 6.8537e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-186.0847, 3.0, 1.49174),  # 1
    (11.2883, 15.69341, None),
    (-271.4427, 1.5, 1.497),
    (9.5378, 4.0, 1.5927),
    (-456.3765, 8.34007, None),  # 5
    (INF, 10.75956, None),
    (-91.6778, 9.0, 1.43875),
    (-10.0114, 1.8, 1.8061),
    (-23.3591, 0.5, None),
    (61.9879, 8.0, 1.48749),  # 10
    (-19.0062, 0.5, None),
    (-131.7084, 4.0, 1.49174),
    (-36.027, 1.44958, None),
    (INF, 25.4, 1.71736),
    (INF, 25.4, 1.5168),  # 15
    (INF, 1.35, 1.5168),
    (INF, -0.01237, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-2a")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
