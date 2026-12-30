"""Projection television lens, 100 mm F/1.6, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 816.2779  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0017021, -2.9009e-07, 1.88e-10, -3.6794e-13, 3.8242e-17, 2.9165e-19, -1.0342e-22, -5.6336e-26),
    4: (0.0, 0.0012588, 3.9162e-08, 1.1306e-09, -1.6892e-12, 7.3467e-17, 1.6012e-18, -5.8335e-22, -3.0312e-25),
    5: (0.0, -0.015349, -2.4396e-06, 9.571e-09, -1.4829e-11, 6.4861e-15, 2.8294e-18, -1.4798e-21, 1.7282e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (136.279, 7.0, 1.491),  # 1
    (INF, 73.0, None),
    (85.212, 11.5, 1.491),
    (-81.147, 39.6, None),
    (INF, 2.0, 1.491),  # 5
    (INF, 0.1, None),
    (INF, 3.5, 1.538),
    (INF, 19.30701, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4577935A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
