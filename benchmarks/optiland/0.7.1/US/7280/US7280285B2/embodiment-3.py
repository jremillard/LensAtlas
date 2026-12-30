"""Projection lens, 9 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13
    1: (0.0, 0.0082627516, 0.014797301, -0.00067205397, -0.0015190674, 4.3216019e-05, 0.00013892431, -2.6166104e-06, -7.6804902e-06, -2.1968786e-07, 3.9341488e-07, 8.9165715e-10),
    2: (-0.2642767, 0.0096314031, 0.010361301, 0.00017387716, -0.0014989853, -9.2767552e-05, 4.0030437e-05, 7.249874e-06, 6.0518944e-06, 2.058672e-06, -9.5364949e-07, -5.4097317e-09),
    9: (-3.8106243, -0.0097464729, 0.054571598, 0.01491598, 0.019380746, 0.0054474407, -0.011446385, -0.0052242157, -0.0020057168, 0.0029105509, -0.0044212375, -0.00017520006),
    10: (2.5403242, -0.0060864393, 0.097297726, 0.032641049, 0.016375459, 0.0026614201, -0.0010284428, -0.004735812, -0.0047522928, -0.0055801735, 0.0024559171, -0.00073955372),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.739, 0.399, 1.49018),  # 1
    (10.725, 0.431, None),
    (3.984, 0.208, 1.80518),
    (2.153, 1.099, None),
    (-20.852, 0.177, 1.51633),  # 5
    (2.449, 5.25, None),
    (3.068, 0.375, 1.84666),
    (26.959, 1.468, None),
    (-3.715, 0.136, 1.49018),
    (-2.975, 0.114, None),  # 10
    (-7.17, 0.416, 1.48749),
    (-1.908, 0.091, 1.78472),
    (2.555, 0.884, 1.497),
    (-2.472, 0.028, None),
    (5.022, 0.895, 1.48749),  # 15
    (-2.856, 0.78, None),
    (INF, 3.126, 1.51633),
    (INF, 0.046, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7280285B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
